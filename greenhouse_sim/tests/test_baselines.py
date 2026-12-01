"""The simple-rule baselines (P25.5, decision 0081): each rule's levels on a
hand-made series of readings, worked out by hand, its reference test; its
provenance file, which validates, names the policy its factory makes and a
reference test that exists; and each run end to end on the climate box and
scored."""

import ast
import importlib.util
import json
from collections.abc import Iterator, Mapping, Sequence
from datetime import UTC, datetime, timedelta
from pathlib import Path
from types import ModuleType
from typing import Final

import pytest
from greenhouse_protocol.actions import ActionKind, SetLevel
from greenhouse_protocol.authorisation import (
    AuthorisationConfig,
    AuthorisationGroup,
    Grant,
    TargetSelector,
)
from greenhouse_protocol.baseline import BaselineProvenance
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
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, Policy, Revise
from greenhouse_protocol.enums import ObservationType, SourceType
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.outcome import OutcomeStatus
from greenhouse_protocol.plan import Principal, PrincipalKind
from greenhouse_protocol.provenance import RecordSource
from pydantic import JsonValue, ValidationError

from greenhouse_sim.baselines import packaged_provenances, provenance
from greenhouse_sim.baselines.naive_heating import NaiveHeating
from greenhouse_sim.baselines.nothing_on import NothingOn
from greenhouse_sim.baselines.thermostat_and_vents import (
    ThermostatAndVents,
    ThermostatAndVentsSettings,
)
from greenhouse_sim.experiment import PolicyEntry
from greenhouse_sim.experiment.paired import EPISODES, SCORES, run_experiment
from greenhouse_sim.services.simulator import Simulator

REPOSITORY: Final = Path(__file__).resolve().parents[2]
PRINCIPAL: Final = Principal(kind=PrincipalKind.POLICY, id="baseline")
# Midnight, the run's start: its first decision.
START: Final = datetime(2026, 1, 1, tzinfo=UTC)
# The house's sensors of its air, two of each quantity, and one outside.
TYPES: Final = {
    "temperature_front": ObservationType.AIR_TEMPERATURE_C,
    "temperature_back": ObservationType.AIR_TEMPERATURE_C,
    "humidity_front": ObservationType.RELATIVE_HUMIDITY_PCT,
    "humidity_back": ObservationType.RELATIVE_HUMIDITY_PCT,
    "station_temperature": ObservationType.OUTSIDE_AIR_TEMPERATURE_C,
}
# Its devices, by what each does, as a context names it.
DOES: Final = {
    "heater": {"heats"},
    "dehumidifier": {"dries", "gives_off_heat"},
    "roof_vent": {"opens"},
    "fan": {"moves_air"},
}


# What a policy that sets levels is granted.
SETS_LEVELS: Final = Grant(kinds=frozenset({ActionKind.SET_LEVEL}))


def _context(
    sensors: Sequence[str] = tuple(TYPES),
    devices: Mapping[str, set[str]] = DOES,
    grant: Grant = SETS_LEVELS,
    high: float = 1.0,
) -> CapabilityContext:
    """A house's context: its `sensors`, its `devices` by what each does,
    each from 0 to `high`, and the policy's `grant`."""
    return CapabilityContext(
        run_id="run",
        epoch=0,
        greenhouse_id="house",
        principal=PRINCIPAL,
        sources=tuple(
            ObservationSource(
                source_id=sensor,
                kind=SourceKind.SENSOR,
                quantities=(ObservedQuantity(observation_type=TYPES[sensor], every_s=300.0),),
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
        grants=(grant,),
    )


def _reading(sensor: str, value: float, taken: datetime) -> Observation:
    return Observation(
        observation_id=f"{sensor}-{taken.isoformat()}",
        greenhouse_id="house",
        plant_id=None,
        timestamp=taken,
        observation_type=TYPES[sensor],
        value=value,
        source=RecordSource(type=SourceType.SIMULATION, source_id="run"),
        sensor_id=sensor,
    )


def _hours(hours: float) -> datetime:
    return START + timedelta(hours=hours)


def _delivery(at: datetime, **reads: float) -> Delivery:
    """Each sensor's reading, taken at the decision's moment."""
    return Delivery(observations=tuple(_reading(s, value, at) for s, value in reads.items()))


def _levels(decision: Decision) -> dict[str, float | str] | None:
    """The levels a decision sets, by device, in its order; none if it keeps
    the plan."""
    if isinstance(decision, Keep):
        return None
    assert isinstance(decision, Revise)
    levels: dict[str, float | str] = {}
    for planned in decision.actions:
        assert isinstance(planned.action, SetLevel)
        assert planned.proposed_by == PRINCIPAL
        levels[planned.action.device_id] = planned.action.level
    return levels


def _started(policy: Policy, context: CapabilityContext | None = None) -> Policy:
    policy.start(context or _context(), OBSERVATIONS_ONLY)
    return policy


def test_nothing_on_keeps_every_level_at_zero() -> None:
    """Its reference test: whatever the air reads, cold, hot or damp, it
    keeps the plan, which is none, so every device stays where the run
    starts it: off."""
    policy = _started(NothingOn({}, None))
    series = [
        (0, {"temperature_front": 5.0, "temperature_back": 5.0, "humidity_front": 99.0}),
        (12, {"temperature_front": 35.0, "temperature_back": 35.0}),
        (13, {}),
    ]

    decisions = [policy.decide(_hours(h), _delivery(_hours(h), **reads)) for h, reads in series]

    assert decisions == [Keep(), Keep(), Keep()]


def test_nothing_on_takes_no_settings_and_no_seed() -> None:
    with pytest.raises(ValueError, match="no settings"):
        NothingOn({"on_below_c": 15.0}, None)
    with pytest.raises(ValueError, match="no seed"):
        NothingOn({}, 1)


def test_example_03s_rule_switches_its_heater_at_its_band() -> None:
    """Its reference test, at example 03's band, 15 to 17 °C: on below 15,
    off above 17, as it was between them, at either edge, or with no
    reading; by its first sensor alone, its last reading delivered since
    the last decision."""
    policy = _started(NaiveHeating({"on_below_c": 15.0, "off_above_c": 17.0}, None))
    # Every five minutes: what the first sensor reads, and the heater's level.
    series: list[tuple[float | None, float | None]] = [
        (16.0, None),  # between: off, as it was
        (14.9, 1.0),  # below 15: on
        (16.0, None),  # between: on, as it was
        (17.0, None),  # at the edge: on still
        (17.1, 0.0),  # above 17: off
        (None, None),  # no reading: off, as it was
    ]
    levels = []
    for step, (reads_c, _) in enumerate(series):
        at = _hours(step * 5 / 60)
        reads = {} if reads_c is None else {"temperature_front": reads_c}
        levels.append(_levels(policy.decide(at, _delivery(at, **reads))))
    # The second sensor of the air is not the rule's; of two readings
    # delivered at once, the last is the one it reads: 16 °C, off still.
    late = _hours(35 / 60)
    levels.append(_levels(policy.decide(late, _delivery(late, temperature_back=10.0))))
    two = (_reading("temperature_front", 14.0, late), _reading("temperature_front", 16.0, late))
    levels.append(_levels(policy.decide(late, Delivery(observations=two))))

    expected = [None if level is None else {"heater": level} for _, level in series]
    assert levels == [*expected, None, None]


def test_example_03s_rule_refuses_a_band_upside_down_and_a_seed() -> None:
    with pytest.raises(ValueError, match="lower than off"):
        NaiveHeating({"on_below_c": 17.0, "off_above_c": 15.0}, None)
    with pytest.raises(ValueError, match="temperature in °C"):
        NaiveHeating({"on_below_c": True, "off_above_c": 17.0}, None)
    with pytest.raises(ValueError, match="no seed"):
        NaiveHeating({"on_below_c": 15.0, "off_above_c": 17.0}, 1)


# A day and the next morning, at the rule's defaults: heating to 18 °C by
# day (on below 17.5, off above 18.5) and 16 °C by night (15.5, 16.5); the
# vents open above 21 °C by day and 19 °C by night, closed below 20 and 18;
# drying on above 87.5 %, off below 82.5 %. Each step: its hour, what each
# sensor reads, and the levels the rule sets, worked out by hand.
HAND_MADE_DAY: Final[list[tuple[float, dict[str, float], dict[str, float] | None]]] = [
    # Night: the air 15.3 °C, the mean of 15.0 and 15.6, below 15.5: heat.
    # The station outside reads 30 °C, which is not the house's air. 87 %
    # is within the humidity band: no drying, as it was.
    (
        0.0,
        {
            "temperature_front": 15.0,
            "temperature_back": 15.6,
            "humidity_front": 86.0,
            "humidity_back": 88.0,
            "station_temperature": 30.0,
        },
        {"heater": 1.0},
    ),
    # 16.6 °C, above 16.5: the heater off. 88 %, above 87.5: drying.
    (
        5 / 60,
        {"temperature_front": 16.0, "temperature_back": 17.2, "humidity_front": 90.0},
        {"heater": 0.0, "dehumidifier": 1.0},
    ),
    # Day from 7 h: 17.3 °C is below the day's 17.5, so it heats; at night
    # it would not. 82 %, the mean of 84 and 80, below 82.5: drying stops.
    (
        7.0,
        {
            "temperature_front": 17.0,
            "temperature_back": 17.6,
            "humidity_front": 84.0,
            "humidity_back": 80.0,
        },
        {"heater": 1.0, "dehumidifier": 0.0},
    ),
    # 21.2 °C: the heater off, above 18.5; the vents open, above 21, and the
    # fan with them.
    (
        12.0,
        {"temperature_front": 21.0, "temperature_back": 21.4},
        {"heater": 0.0, "roof_vent": 1.0, "fan": 1.0},
    ),
    # 20.1 °C, not below 20: the vents stay open.
    (12 + 5 / 60, {"temperature_front": 20.2, "temperature_back": 20.0}, None),
    # 19.85 °C, below 20: the vents close, the fan stops.
    (
        12 + 10 / 60,
        {"temperature_front": 19.8, "temperature_back": 19.9},
        {"roof_vent": 0.0, "fan": 0.0},
    ),
    # Night from 19 h: 19.3 °C is above the night's 19, so the vents open;
    # by day they would not.
    (
        19.0,
        {"temperature_front": 19.2, "temperature_back": 19.4},
        {"roof_vent": 1.0, "fan": 1.0},
    ),
    # The next night: 17.9 °C, below 18, closes them.
    (
        24.0,
        {"temperature_front": 18.0, "temperature_back": 17.8},
        {"roof_vent": 0.0, "fan": 0.0},
    ),
    # The next day, from 31 h: 17.4 °C, below 17.5, heats again.
    (31.0, {"temperature_front": 17.4, "temperature_back": 17.4}, {"heater": 1.0}),
]


def test_the_thermostat_and_vents_follow_a_hand_made_day() -> None:
    """Its reference test: each loop's levels at its defaults on a
    hand-made day, worked out by hand (`HAND_MADE_DAY`): the mean of the
    house's sensors of each quantity, a setpoint by day and another by
    night, each loop switching at its band's edges and holding between
    them, the heater never on while the vents are open."""
    policy = _started(ThermostatAndVents({}, None))

    levels = [
        _levels(policy.decide(_hours(hours), _delivery(_hours(hours), **reads)))
        for hours, reads, _ in HAND_MADE_DAY
    ]

    assert levels == [expected for _, _, expected in HAND_MADE_DAY]


def test_the_thermostat_and_vents_read_each_sensors_latest_reading() -> None:
    """A sensor's reading taken earlier and delivered later does not stand
    for its newer one; a sensor that delivers nothing is read at its
    latest: the air 16.0 °C, the mean of the front's 16.0 at 00:05 and
    the back's 16.0 at 00:10, within the night's band, holds the heater
    off."""
    policy = _started(ThermostatAndVents({}, None))
    hours, reads, _ = HAND_MADE_DAY[1]
    policy.decide(_hours(0), _delivery(_hours(0), **HAND_MADE_DAY[0][1]))
    policy.decide(_hours(hours), _delivery(_hours(hours), **reads))

    late = Delivery(
        observations=(
            _reading("temperature_front", 10.0, _hours(0)),
            _reading("temperature_back", 16.0, _hours(10 / 60)),
        )
    )

    assert policy.decide(_hours(10 / 60), late) == Keep()


def test_the_thermostat_and_vents_act_on_what_their_context_lets_them() -> None:
    """Only the devices its grants let it set; no dehumidifier without a
    sensor of the air's humidity; each level within its device's range;
    and a device that does two things taken for the first of heating,
    drying, opening and moving air."""
    devices = DOES | {"door": {"opens"}, "heat_pump": {"moves_air", "heats"}}
    granted = SETS_LEVELS.model_copy(
        update={
            "targets": TargetSelector(
                devices=frozenset({"heater", "heat_pump", "roof_vent", "fan"})
            )
        }
    )
    sensors = ("temperature_front", "temperature_back")
    policy = _started(ThermostatAndVents({}, None), _context(sensors, devices, granted, 0.5))

    cold = policy.decide(_hours(0), _delivery(_hours(0), temperature_front=10.0))
    warm = policy.decide(_hours(12), _delivery(_hours(12), temperature_front=30.0))

    assert _levels(cold) == {"heater": 0.5, "heat_pump": 0.5}
    assert _levels(warm) == {"heater": 0.0, "roof_vent": 0.5, "fan": 0.5, "heat_pump": 0.0}


def test_the_thermostat_and_vents_refuse_settings_that_heat_and_vent_at_once() -> None:
    # By day the vents would close at 19.5 °C (20.5 - 1), 1 °C above where
    # the heater switches off (18.5): within the dead band once it is 1.5.
    assert ThermostatAndVentsSettings(venting_day_c=20.5).venting_day_c == 20.5
    with pytest.raises(ValidationError, match="by day, the vents close 1 °C above"):
        ThermostatAndVentsSettings(venting_day_c=20.5, dead_band_c=1.5)
    with pytest.raises(ValidationError, match="by night"):
        ThermostatAndVentsSettings(heating_night_c=18.0)
    with pytest.raises(ValidationError, match="day starts before its night"):
        ThermostatAndVentsSettings(day_from_s=20 * 3600.0)
    with pytest.raises(ValidationError, match="between dry air and saturation"):
        ThermostatAndVentsSettings(humidity_pct=98.0)
    with pytest.raises(ValidationError, match="extra"):
        ThermostatAndVents({"heating_c": 18.0}, None)
    with pytest.raises(ValueError, match="no seed"):
        ThermostatAndVents({}, 1)
    with pytest.raises(ValueError, match="no sensor reads it"):
        _started(ThermostatAndVents({}, None), _context(sensors=("humidity_front",)))


# The economic controller's house model, a file its settings name.
HOUSE_MODEL: Final = Path(__file__).resolve().parents[1] / (
    "greenhouse_sim/baselines/economic_nmpc.house.v1.json"
)


def _settings(provenance_of: BaselineProvenance) -> dict[str, JsonValue]:
    """The settings its provenance's parameters give, those its factory takes."""
    if provenance_of.name == "naive_heating":
        return {p.name: p.value for p in provenance_of.parameters if p.name != "decide_every_s"}
    if provenance_of.name == "economic_nmpc":
        return {"house_model": str(HOUSE_MODEL)}
    return {}


def _example(name: str) -> ModuleType:
    spec = importlib.util.spec_from_file_location(name, REPOSITORY / "examples" / f"{name}.py")
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


# Each packaged baseline's fidelity: the conventional controller adapts
# GreenLight's controls, a grower's practice drives them as a proxy, and
# the economic controller adapts its paper; the rest are the repository's
# own rules.
FIDELITY: Final = {
    "agc4_reference_setpoints": "proxy",
    "controller_loops": "own_rule",
    "economic_nmpc": "adapted",
    "katzin_2021_controls": "adapted",
    "naive_heating": "own_rule",
    "nothing_on": "own_rule",
    "thermostat_and_vents": "own_rule",
}

# The references' information; every other baseline is matched.
INFORMATION: Final = {"controller_loops": "privileged", "economic_nmpc": "oracle"}


def test_each_baselines_provenance_names_the_policy_its_factory_makes() -> None:
    """Each packaged file validates, is named for its baseline, and names
    the policy its factory makes from its parameters: its identity and its
    cadence. Each is matched, but the house's own controller, a privileged
    reference, and the published economic controller, an oracle; an own
    rule's source is its module."""
    assert [p.name for p in packaged_provenances()] == list(FIDELITY)
    for described in packaged_provenances():
        made = PolicyEntry(factory=described.factory, settings=_settings(described)).make()
        cadence = {p.name: p.value for p in described.parameters}["decide_every_s"]

        assert (made.identity.name, made.identity.version) == (
            described.name,
            described.version,
        )
        assert made.decide_every_s == cadence
        assert described.fidelity == FIDELITY[described.name]
        assert described.information == INFORMATION.get(described.name, "matched")
        if described.fidelity == "own_rule":
            assert (REPOSITORY / described.source.section).is_file()


def test_each_baselines_reference_test_exists() -> None:
    """Each names its reference test by a node id: a test function of a
    file in the repository."""
    for described in packaged_provenances():
        path, name = described.reference_test.split("::")
        tree = ast.parse((REPOSITORY / path).read_text())
        tests = {node.name for node in tree.body if isinstance(node, ast.FunctionDef)}
        assert name in tests, described.reference_test


def test_the_parameters_are_the_rules_own() -> None:
    """Example 03's rule's band is example 03's; the thermostat's
    parameters are its settings' defaults, each one."""
    example = _example("03_close_the_loop")
    naive = {p.name: p.value for p in provenance("naive_heating").parameters}
    thermostat = {p.name: p.value for p in provenance("thermostat_and_vents").parameters}

    assert naive == {
        "on_below_c": example.ON_BELOW_C,
        "off_above_c": example.OFF_ABOVE_C,
        "decide_every_s": example.STEP_S,
    }
    assert thermostat == ThermostatAndVentsSettings().model_dump()
    assert provenance("nothing_on").reads == ()
    assert provenance("nothing_on").gives == ()


def test_example_06s_rule_is_the_baseline() -> None:
    """Example 06's factory, `naive_heating:NaiveHeating`, gives the baseline
    itself, so its episodes' digests are the baseline's."""
    assert _example("naive_heating").NaiveHeating is NaiveHeating


# Each baseline, half an hour on the climate box's own still, cold night,
# its first condition in example 06: the heater 10 kW, its air 16 °C and
# 85 % at the start.
END_S: Final = 1800.0
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="baselines",
            principals=frozenset({PRINCIPAL}),
            grants=(SETS_LEVELS,),
        ),
    ),
)
BASELINES: Final = (
    {"factory": "greenhouse_sim.baselines.nothing_on:NothingOn"},
    {
        "factory": "greenhouse_sim.baselines.naive_heating:NaiveHeating",
        "settings": {"on_below_c": 15.0, "off_above_c": 17.0},
    },
    {"factory": "greenhouse_sim.baselines.thermostat_and_vents:ThermostatAndVents"},
)
EXPERIMENT: Final = {
    "experiment_id": "simple_rules",
    "scenario_id": "climate_box",
    "principal": PRINCIPAL.model_dump(mode="json"),
    "end_s": END_S,
    "conditions": [{"seed": 1}],
    "policies": list(BASELINES),
}

type Values = dict[tuple[str, str | None], MeasureValue]
# The measures read: the heat given, and each device's hours at full level.
HEAT: Final = "heat-given"
RAN: Final = "device-level-hours"


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    """The three baselines run as an experiment's policies, each made from
    its factory by its import path, its record and scores written."""
    out = tmp_path_factory.mktemp("results")
    with Simulator(authorisation=AUTHORISATION) as simulator:
        run_experiment(simulator, json.dumps(EXPERIMENT).encode(), out, said=lambda _: None)
    yield out


def _ran(results: Path, number: int) -> tuple[EpisodeRecord, Values]:
    record = EpisodeRecord.model_validate_json((results / EPISODES / f"{number}.json").read_text())
    scores = EpisodeScores.model_validate_json((results / SCORES / f"{number}.json").read_text())
    assert scores.record_digest == record.digest
    return record, {(scored.name, scored.of): scored.value for scored in scores.measures}


def test_each_baseline_runs_on_the_climate_box_and_is_scored(results: Path) -> None:
    """Each runs end to end, its record naming it, every action it gave
    carried out, and is scored: nothing on gives no heat and leaves every
    device off; example 03's rule heats; the thermostat heats and dries
    the damp night's air, its vents shut and its fan still."""
    ran = [_ran(results, number) for number in range(len(BASELINES))]
    for (record, _), name in zip(
        ran, ("nothing_on", "naive_heating", "thermostat_and_vents"), strict=True
    ):
        assert record.policy.identity.name == name
        assert all(outcome.status == OutcomeStatus.EXECUTED for outcome in record.outcomes)
    (_, nothing), (_, naive), (thermostats, thermostat) = ran

    ran_hours = {of: value for (name, of), value in nothing.items() if name == RAN}
    assert nothing[(HEAT, None)] == 0.0
    assert ran_hours and set(ran_hours.values()) == {0.0}
    assert _number(naive[(HEAT, None)]) > 0
    assert _number(thermostat[(HEAT, None)]) > 0
    assert _number(thermostat[(RAN, "dehumidifier")]) > 0
    assert thermostat[(RAN, "fan")] == 0.0
    # No vent, nor the door, was opened: the night's air never reached 19 °C.
    assert {_device(outcome.action) for outcome in thermostats.outcomes} == {
        "heater",
        "dehumidifier",
    }


def _device(action: object) -> str:
    assert isinstance(action, SetLevel)
    return action.device_id


def _number(value: MeasureValue) -> float:
    assert isinstance(value, float), value
    return value
