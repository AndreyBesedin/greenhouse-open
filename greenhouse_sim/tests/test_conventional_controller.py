"""The conventional controller (P25.6, decision 0081): GreenLight's controls
for Katzin (2021) as a baseline, `katzin_2021_controls`.

Its reference test holds its lines to GreenLight's own, evaluated apart on
a made-up day and committed as expected values
(`research/baselines/katzin_2021_controls/`), within a tolerance stated
before the comparison; its parameters are GreenLight's, as GreenLight read
them; its departures, the levels rounded and sent on change, the day told
by a PAR sensor, the sensors' mean and the devices it sets, are held to
cases worked out by hand; and it runs end to end on the climate box and is
scored."""

import json
import math
from collections.abc import Callable, Iterator, Mapping, Sequence
from datetime import UTC, datetime, timedelta
from functools import cache
from itertools import pairwise
from pathlib import Path
from typing import Any, Final

import pytest
from greenhouse_protocol.actions import ActionKind, SetLevel
from greenhouse_protocol.authorisation import (
    AuthorisationConfig,
    AuthorisationGroup,
    Grant,
    TargetSelector,
)
from greenhouse_protocol.benchmark import EpisodeScores, MeasureValue
from greenhouse_protocol.budget import OBSERVATIONS_ONLY
from greenhouse_protocol.context import (
    CapabilityContext,
    DeviceControl,
    ObservationSource,
    ObservedQuantity,
    SourceKind,
)
from greenhouse_protocol.contracts.gateway import GatewayLimits
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, Revise
from greenhouse_protocol.enums import ObservationType, SourceType
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.outcome import OutcomeStatus
from greenhouse_protocol.plan import Principal, PrincipalKind
from greenhouse_protocol.provenance import RecordSource
from pydantic import JsonValue, ValidationError

from greenhouse_sim.baselines import provenance
from greenhouse_sim.baselines.katzin_2021_controls import (
    Katzin2021Controls,
    Katzin2021Settings,
    Lines,
    smoothed_band,
)
from greenhouse_sim.experiment.paired import EPISODES, SCORES, run_experiment
from greenhouse_sim.services.simulator import Simulator

REPOSITORY: Final = Path(__file__).resolve().parents[2]
REFERENCE: Final = (
    REPOSITORY / "research/baselines/katzin_2021_controls/reference/control_reference.json"
)
NAME: Final = "katzin_2021_controls"

# The tolerance its lines are held to, stated before they are compared:
# every line, a level from 0 to 1 or a setpoint in °C, within 1e-12 of
# GreenLight's, absolute, at every moment of the made-up day, given that
# moment's air temperature, relative humidity and day switch exactly.
# - The lines are arithmetic in closed form, in double precision: written
#   from their definitions they differ from GreenLight's numpy by a unit in
#   the last place at most, 1.1e-16 on a level.
# - The exponential may differ between platforms' libraries by a few units
#   in the last place: about 1e-16 on a level. The bound leaves four orders
#   of magnitude above both.
# - The smallest mistake that matters, a setpoint or a band 0.01 K off,
#   moves a level by up to 0.023, ten orders of magnitude above it.
# - Absolute, as a level near 0 (2.5e-10 at the night's start) means
#   nothing relative to itself.
TOLERANCE: Final = 1e-12

# GreenLight's lines, by their keys, and the controller's that each is held to.
OURS: Final[dict[str, Callable[[Lines], float]]] = {
    "heatSetPoint": lambda lines: lines.setpoints.heating_c,
    "heatMax": lambda lines: lines.setpoints.venting_c,
    "uBoil": lambda lines: lines.heater,
    "ventHeat": lambda lines: lines.for_heat,
    "ventRh": lambda lines: lines.for_humidity,
    "ventCold": lambda lines: lines.for_cold,
    "uRoof": lambda lines: lines.vents,
}
# The settings, and the parameter of GreenLight's controls each defaults to.
GREENLIGHTS: Final = {
    "heating_day_c": "tSpDay",
    "heating_night_c": "tSpNight",
    "heating_band_c": "tHeatBand",
    "venting_dead_zone_c": "heatDeadZone",
    "venting_band_c": "ventHeatPband",
    "humidity_max_pct": "rhMax",
    "humidity_band_pct": "ventRhPband",
    "vents_off_below_c": "tVentOff",
    "cold_band_c": "ventColdPband",
}
# GreenLight 2.0.7, as the crop reproduction's `setup.sh` pins its wheel,
# and the two definition files the expected values were worked out from.
GREENLIGHT: Final = "2.0.7"
WHEEL_SHA256: Final = "67b24ac7138cea3cc91cbba801ba1a33114ff006921f28add4313817870eaf9e"
DEFINITIONS: Final = "models/katzin_2021/definition/vanthoor_2011"
FILES_SHA256: Final = {
    f"{DEFINITIONS}/greenhouse_vanthoor_2011_chapter_8.json": (
        "c0fb7a025533f15b80cb6cd60aafdc19be9fe42df6b8183cf97b83fc086138b3"
    ),
    f"{DEFINITIONS}/controls_katzin_2021.json": (
        "881ae42f389b714a1ace3674090e89d44ee0845a99fa438b91afec1fc84a66e2"
    ),
}


@cache
def _reference() -> dict[str, Any]:
    reference: dict[str, Any] = json.loads(REFERENCE.read_text())
    return reference


def _lines_of(row: Mapping[str, float], settings: Katzin2021Settings) -> Lines:
    """The controller's lines given a moment's inputs: GreenLight's
    relative humidity, worked out from its vapour pressure, rather than
    the one the day was made up with, so that its saturation pressure is
    not the controller's to copy."""
    return settings.lines(row["tAir"], row["rhIn"], settings.setpoints(row["isDay"]))


def _furthest(settings: Katzin2021Settings) -> dict[str, float]:
    """How far each of the controller's lines lies from GreenLight's, the
    furthest over the made-up day, by GreenLight's key."""
    furthest = dict.fromkeys(OURS, 0.0)
    for row in _reference()["rows"]:
        lines = _lines_of(row, settings)
        for key, ours in OURS.items():
            furthest[key] = max(furthest[key], abs(ours(lines) - row[key]))
    return furthest


def test_its_lines_are_greenlights_on_the_same_inputs() -> None:
    """Its reference test: at each of the made-up day's 288 moments, every
    line, the setpoints, the heater's level and the vents' lines, within
    `TOLERANCE` of GreenLight's own. The day crosses every line through its
    edges and its middle, by day and by night, and each of the vents'
    three lines in turn is the one that sets them."""
    rows = _reference()["rows"]
    setting = {
        line: sum(row["uRoof"] == row[line] for row in rows)
        for line in ("ventCold", "ventHeat", "ventRh")
    }

    furthest = _furthest(Katzin2021Settings())

    assert len(rows) == 288
    assert all(count > 0 for count in setting.values()), setting
    assert {row["uBoil"] for row in rows if row["uBoil"] == 0.5}
    assert all(distance <= TOLERANCE for distance in furthest.values()), furthest


@pytest.mark.parametrize(
    ("setting", "moved"),
    [("heating_night_c", 18.51), ("venting_band_c", 4.01), ("humidity_max_pct", 87.01)],
)
def test_the_comparison_sees_a_setting_moved_by_a_hundredth(setting: str, moved: float) -> None:
    """A comparison that cannot fail is worth nothing: a setpoint or a band
    a hundredth off is seen, far beyond the tolerance."""
    furthest = _furthest(Katzin2021Settings.model_validate({setting: moved}))

    assert max(furthest.values()) > 1e6 * TOLERANCE


def test_its_reference_is_greenlight_2_0_7() -> None:
    """The expected values are GreenLight 2.0.7's, its wheel the one pinned
    and its definitions those files, so that a later GreenLight comes as a
    new reference rather than as a silent change; the provenance names the
    same."""
    reference = _reference()
    source = provenance(NAME).source

    assert reference["greenlight"] == GREENLIGHT
    assert reference["wheel_sha256"] == WHEEL_SHA256
    assert reference["files"] == FILES_SHA256
    assert source.version is not None and WHEEL_SHA256 in source.version
    assert FILES_SHA256[f"{DEFINITIONS}/controls_katzin_2021.json"] in source.section


def test_its_parameters_are_greenlights() -> None:
    """Each of the rules' settings defaults to GreenLight's value, as
    GreenLight read it, and its provenance names the key; GreenLight allows
    no mechanical dehumidification, so venting for humidity starts at
    `rhMax`; and the provenance's parameters are the settings' defaults,
    every one of them but the day sensor, which by default is the house's
    only one."""
    theirs = _reference()["parameters"]
    defaults = Katzin2021Settings().model_dump()
    described = {p.name: p for p in provenance(NAME).parameters}

    assert {s: defaults[s] for s in GREENLIGHTS} == {
        s: theirs[key]["value"] for s, key in GREENLIGHTS.items()
    }
    assert all(f"> {key} (" in described[s].source for s, key in GREENLIGHTS.items())
    assert theirs["mechAllowed"]["value"] == 0.0
    assert {name: p.value for name, p in described.items()} == {
        name: value for name, value in defaults.items() if name != "day_sensor"
    }
    assert defaults["day_sensor"] is None


def test_smoothed_band_at_its_edges_and_middle() -> None:
    """Katzin's (2021) Eq. 4.4, by hand: 1/101 of the way at its setpoint,
    half way at half its band and 100/101 at its band's far edge, falling
    for a negative band and between any two ends; and an air far beyond its
    band, where exp would overflow, gives the end it nears."""
    assert smoothed_band(20.0, 20.0, 4.0) == pytest.approx(1 / 101, abs=1e-15)
    assert smoothed_band(22.0, 20.0, 4.0) == 0.5
    assert smoothed_band(24.0, 20.0, 4.0) == pytest.approx(100 / 101, abs=1e-15)
    assert smoothed_band(17.5, 18.0, -1.0) == 0.5
    assert smoothed_band(17.0, 18.0, -1.0) == pytest.approx(100 / 101, abs=1e-15)
    assert smoothed_band(17.5, 18.0, -1.0, low=1.0, high=0.0) == 0.5
    assert smoothed_band(500.0, 18.0, -1.0) == 0.0
    assert smoothed_band(-500.0, 18.0, -1.0) == 1.0


def test_its_levels_are_rounded_to_the_nearest_twentieth_half_a_step_up() -> None:
    settings = Katzin2021Settings()
    levels = [0.0, 0.0249, 0.0251, 0.0749, 0.0751, 0.5, 0.9749, 0.99, 1.0]

    assert [settings.rounded(level) for level in levels] == pytest.approx(
        [0.0, 0.0, 0.05, 0.05, 0.1, 0.5, 0.95, 1.0, 1.0], abs=1e-15
    )


PRINCIPAL: Final = Principal(kind=PrincipalKind.POLICY, id="baseline")
START: Final = datetime(2026, 4, 15, tzinfo=UTC)
# The house's sensors: two of the air's temperature and of its humidity,
# one outside, and a PAR sensor under the roof and another at the canopy.
TYPES: Final = {
    "temperature_front": ObservationType.AIR_TEMPERATURE_C,
    "temperature_back": ObservationType.AIR_TEMPERATURE_C,
    "humidity_front": ObservationType.RELATIVE_HUMIDITY_PCT,
    "humidity_back": ObservationType.RELATIVE_HUMIDITY_PCT,
    "station_temperature": ObservationType.OUTSIDE_AIR_TEMPERATURE_C,
    "par_roof": ObservationType.PAR_UMOL_M2_S,
    "par_canopy": ObservationType.PAR_UMOL_M2_S,
}
ONE_PAR: Final = tuple(sensor for sensor in TYPES if sensor != "par_canopy")
# The benchmark greenhouse's devices, by what each does.
DOES: Final = {
    "heater": {"heats"},
    "roof_vent_1": {"opens"},
    "roof_vent_2": {"opens"},
    "door": {"opens"},
    "fan": {"moves_air"},
    "dehumidifier": {"dries", "gives_off_heat"},
}
# The vents a policy may set.
VENTS: Final = ("roof_vent_1", "roof_vent_2")
# Every device but the door, as the benchmark grants them.
GRANTED: Final = Grant(
    kinds=frozenset({ActionKind.SET_LEVEL}),
    targets=TargetSelector(devices=frozenset(DOES) - {"door"}),
)


def _context(
    sensors: Sequence[str] = ONE_PAR,
    devices: Mapping[str, set[str]] = DOES,
    high: float = 1.0,
) -> CapabilityContext:
    return CapabilityContext(
        run_id="run",
        epoch=0,
        greenhouse_id="house",
        principal=PRINCIPAL,
        sources=tuple(
            ObservationSource(
                source_id=sensor,
                kind=SourceKind.SENSOR,
                quantities=(ObservedQuantity(observation_type=TYPES[sensor], every_s=60.0),),
            )
            for sensor in sensors
        ),
        devices=tuple(
            DeviceControl(device_id=device, does=frozenset(does), high=high)
            for device, does in devices.items()
        ),
        targets=(),
        crops=(),
        limits=GatewayLimits(max_actions=10, max_occurrences=10),
        grants=(GRANTED,),
    )


def _started(context: CapabilityContext | None = None, **settings: JsonValue) -> Katzin2021Controls:
    policy = Katzin2021Controls(dict(settings), None)
    policy.start(context or _context(), OBSERVATIONS_ONLY)
    return policy


def _delivery(at: datetime, **reads: float) -> Delivery:
    """Each sensor's reading, taken at the decision's moment."""
    return Delivery(
        observations=tuple(
            Observation(
                observation_id=f"{sensor}-{at.isoformat()}",
                greenhouse_id="house",
                plant_id=None,
                timestamp=at,
                observation_type=TYPES[sensor],
                value=value,
                source=RecordSource(type=SourceType.SIMULATION, source_id="run"),
                sensor_id=sensor,
            )
            for sensor, value in reads.items()
        )
    )


def _levels(decision: Decision) -> dict[str, float] | None:
    """The levels a decision sets, by device; none if it keeps the plan."""
    if isinstance(decision, Keep):
        return None
    assert isinstance(decision, Revise)
    levels = {}
    for planned in decision.actions:
        assert isinstance(planned.action, SetLevel)
        assert isinstance(planned.action.level, float)
        assert planned.proposed_by == PRINCIPAL
        levels[planned.action.device_id] = planned.action.level
    return levels


def _minutes(minutes: float) -> datetime:
    return START + timedelta(minutes=minutes)


def test_it_sends_greenlights_levels_rounded_as_they_change() -> None:
    """On the made-up day, read through its sensors: the air's temperature
    as two sensors 0.5 K either side of it, its humidity as GreenLight's,
    and the sun on the PAR sensor by day. At every moment whose day switch
    is 0 or 1, it sends the heater GreenLight's `uBoil`, and each vent its
    `uRoof`, rounded to the nearest 0.05, when the rounded level differs
    from the last it sent; between dawn's ramp it is not asked. None of
    GreenLight's levels lies within 1e-6 of a step's edge, so the rounding
    of the two is the same."""
    rows = [row for row in _reference()["rows"] if row["isDay"] in {0.0, 1.0}]
    policy = _started()
    sent: dict[str, float] = {}
    expected, got = [], []
    for row in rows:
        at = _minutes(row["time_s"] / 60)
        wanted: dict[str, float] = {}
        for devices, level in ((("heater",), row["uBoil"]), (VENTS, row["uRoof"])):
            assert abs(level / 0.05 - math.floor(level / 0.05) - 0.5) > 1e-6
            rounded = math.floor(level / 0.05 + 0.5) * 0.05
            wanted |= {device: rounded for device in devices if sent.get(device, 0.0) != rounded}
        sent |= wanted
        expected.append(wanted or None)
        reads = {
            "temperature_front": row["tAir"] - 0.5,
            "temperature_back": row["tAir"] + 0.5,
            "humidity_front": row["rhIn"],
            "humidity_back": row["rhIn"],
            "par_roof": 300.0 * row["isDay"],
        }
        got.append(_levels(policy.decide(at, _delivery(at, **reads))))

    assert len(rows) == 277
    assert sum(1 for wanted in expected if wanted and "heater" in wanted) == 22
    assert sum(1 for wanted in expected if wanted and VENTS[0] in wanted) == 42
    assert got == expected


# A still night and day at 18 °C and 80 %, worked out by hand, by the
# rules' defaults. By night, the heating setpoint 18.5 °C: 18 °C is half
# way down its band, so the heater stands at 0.5; the vents close for the
# cold from 17.5 °C down, so they are free (0.9999), and venting for
# humidity at 80 %, 7 % below where it starts, is 0.0027, which rounds to
# 0. By day, the setpoint 19.5 °C: 18 °C is 1.5 K below it, so the heater
# is at 0.9999, which rounds to 1; the vents close for the cold half way,
# at 18 °C, and humidity asks 0.0027 of them: 0 still.
STILL: Final = {
    "temperature_front": 17.6,
    "temperature_back": 18.4,
    "humidity_front": 79.0,
    "humidity_back": 81.0,
    "station_temperature": 5.0,
}


def test_its_day_is_told_by_its_par_sensor_and_its_air_by_the_mean() -> None:
    """Before the PAR sensor has read, night; while it reads 0, night; above
    0, day; at once, both ways. The air is the mean of the house's two
    sensors of each quantity, 18 °C and 80 % (`STILL`): the front's
    17.6 °C alone would put the heater at 0.975 by night, rounded to 1.
    Nothing is sent while the rounded levels stay as they were."""
    policy = _started()
    steps = [
        ({}, {"heater": 0.5}),
        ({"par_roof": 0.0}, None),
        ({"par_roof": 0.5}, {"heater": 1.0}),
        ({"par_roof": 0.5}, None),
        ({"par_roof": 0.0}, {"heater": 0.5}),
    ]

    levels = [
        _levels(policy.decide(_minutes(n), _delivery(_minutes(n), **STILL, **light)))
        for n, (light, _) in enumerate(steps)
    ]

    assert levels == [expected for _, expected in steps]


def test_it_waits_for_the_airs_temperature_and_humidity() -> None:
    policy = _started()
    hot = {"temperature_front": 30.0, "temperature_back": 30.0}

    assert policy.decide(_minutes(0), _delivery(_minutes(0), **hot)) == Keep()
    assert _levels(policy.decide(_minutes(1), _delivery(_minutes(1), humidity_front=60.0))) == {
        "roof_vent_1": 1.0,
        "roof_vent_2": 1.0,
    }


def test_it_sets_the_granted_heaters_and_vents_alone_within_their_range() -> None:
    """By day at 26.5 °C, half way up venting for heat's band (24.5 to
    28.5 °C): every vent it may set at 0.5, the door, which it may not, left
    as it is, and the heater off, as it started. At 10 °C by night, the
    heater full and the vents shut, as they were. The fan and the
    dehumidifier, which it may set, it never does; and a range up to 0.4
    holds every level within it."""
    policy = _started()
    hot = {**STILL, "temperature_front": 26.5, "temperature_back": 26.5, "par_roof": 900.0}
    cold = {**STILL, "temperature_front": 10.0, "temperature_back": 10.0, "par_roof": 0.0}
    narrow = _started(_context(high=0.4))

    assert _levels(policy.decide(_minutes(0), _delivery(_minutes(0), **hot))) == {
        "roof_vent_1": 0.5,
        "roof_vent_2": 0.5,
    }
    assert _levels(policy.decide(_minutes(1), _delivery(_minutes(1), **cold))) == {
        "heater": 1.0,
        "roof_vent_1": 0.0,
        "roof_vent_2": 0.0,
    }
    assert _levels(narrow.decide(_minutes(0), _delivery(_minutes(0), **cold))) == {"heater": 0.4}


def test_its_day_sensor_is_the_houses_only_one_or_the_one_named() -> None:
    """With two PAR sensors, the one named: the canopy's reading of light
    does not make it day when the roof's does not."""
    both = tuple(TYPES)
    policy = _started(_context(sensors=both), day_sensor="par_roof")
    lit_canopy = {**STILL, "par_canopy": 4.0, "par_roof": 0.0}

    assert _levels(policy.decide(_minutes(0), _delivery(_minutes(0), **lit_canopy))) == {
        "heater": 0.5
    }
    with pytest.raises(ValueError, match="named by their day_sensor setting"):
        _started(_context(sensors=both))
    with pytest.raises(ValueError, match="not one of the house's PAR sensors"):
        _started(_context(sensors=both), day_sensor="temperature_front")
    with pytest.raises(ValueError, match="there are \\[\\]"):
        _started(_context(sensors=ONE_PAR[:-1]))


def test_it_refuses_settings_against_greenlights_signs_and_a_seed() -> None:
    with pytest.raises(ValidationError, match="heating_band_c"):
        Katzin2021Settings(heating_band_c=1.0)
    with pytest.raises(ValidationError, match="venting_band_c"):
        Katzin2021Settings(venting_band_c=-4.0)
    with pytest.raises(ValidationError, match="cold_band_c"):
        Katzin2021Settings(cold_band_c=1.0)
    with pytest.raises(ValidationError, match="extra"):
        Katzin2021Controls({"heating_c": 18.0}, None)
    with pytest.raises(ValueError, match="no seed"):
        Katzin2021Controls({}, 1)
    with pytest.raises(ValueError, match="relative_humidity_pct: no sensor reads it"):
        _started(_context(sensors=("temperature_front", "par_roof")))


# Ten minutes of the climate box's own still, cold night, its first
# condition in example 06: the heater 10 kW, its air 16 °C and 85 % at the
# start, 8 °C outside; its one PAR sensor under the roof. Every device but
# the door granted. Each new level costs its house air a new set of terms,
# so ten minutes, three levels, are what a short run can afford.
END_S: Final = 600.0
BOX_DEVICES: Final = frozenset(
    {"heater", "fan", "dehumidifier", "roof_vent", "side_vent", "side_vent_left"}
)
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="baselines",
            principals=frozenset({PRINCIPAL}),
            grants=(
                Grant(
                    kinds=frozenset({ActionKind.SET_LEVEL}),
                    targets=TargetSelector(devices=BOX_DEVICES),
                ),
            ),
        ),
    ),
)
EXPERIMENT: Final = {
    "experiment_id": "conventional_controller",
    "scenario_id": "climate_box",
    "principal": PRINCIPAL.model_dump(mode="json"),
    "end_s": END_S,
    "conditions": [{"seed": 1}],
    "policies": [{"factory": "greenhouse_sim.baselines.katzin_2021_controls:Katzin2021Controls"}],
}


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    out = tmp_path_factory.mktemp("results")
    with Simulator(authorisation=AUTHORISATION) as simulator:
        run_experiment(simulator, json.dumps(EXPERIMENT).encode(), out, said=lambda _: None)
    yield out


def test_it_runs_on_the_climate_box_and_is_scored(results: Path) -> None:
    """It runs end to end, every action it gave carried out, and is scored:
    on the cold night it heats the air from 16 °C, full at first, then at
    levels in steps of 0.05, some between off and full, each unlike the
    last; and runs no fan or dehumidifier. Its vents stay shut, the air
    below where venting for heat starts and too dry for venting for
    humidity to reach a step."""
    record = EpisodeRecord.model_validate_json((results / EPISODES / "0.json").read_text())
    scores = EpisodeScores.model_validate_json((results / SCORES / "0.json").read_text())
    values = {(scored.name, scored.of): scored.value for scored in scores.measures}
    heater = [
        outcome.action.level
        for outcome in record.outcomes
        if isinstance(outcome.action, SetLevel)
        and outcome.action.device_id == "heater"
        and isinstance(outcome.action.level, float)
    ]

    assert record.policy.identity.name == NAME
    assert scores.record_digest == record.digest
    assert all(outcome.status == OutcomeStatus.EXECUTED for outcome in record.outcomes)
    assert {_device(outcome.action) for outcome in record.outcomes} == {"heater"}
    assert heater[0] == 1.0
    assert any(0.0 < level < 1.0 for level in heater)
    assert all(level == pytest.approx(round(level / 0.05) * 0.05) for level in heater)
    assert all(a != b for a, b in pairwise(heater))
    assert _number(values[("heat-given", None)]) > 0
    assert values[("device-level-hours", "fan")] == 0.0
    assert values[("device-level-hours", "dehumidifier")] == 0.0


def _device(action: object) -> str:
    assert isinstance(action, SetLevel)
    return action.device_id


def _number(value: MeasureValue) -> float:
    assert isinstance(value, float), value
    return value
