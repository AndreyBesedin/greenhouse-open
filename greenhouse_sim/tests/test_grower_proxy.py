"""A grower's practice, as a proxy (P25.8, decision 0081):
`agc4_reference_setpoints`, the conventional controller's rules driven by
AGC4's Reference compartment's setpoints by hour of the day.

Its packaged table validates, with no gap over its period, and its
provenance names it by digest; the humidity deficit becomes a relative
humidity as worked out by hand; at each hour of the run's day it steers to
that hour's setpoints; and it runs end to end on the climate box and is
scored. Its reference test, that the table is the adapter's setpoints over
its period, reads the fetched archive (`tests/test_agc4_reference_setpoints.py`).
"""

import hashlib
import json
import math
from collections.abc import Iterator
from datetime import UTC, datetime, timedelta
from importlib.resources import files
from pathlib import Path
from typing import Final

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
from pydantic import ValidationError

from greenhouse_sim.baselines import provenance
from greenhouse_sim.baselines.agc4_reference_setpoints import (
    TABLE_FILE,
    Agc4ReferenceSetpoints,
    SetpointTable,
    humidity_at_deficit_pct,
    packaged_table,
)
from greenhouse_sim.baselines.katzin_2021_controls import ConventionalRules
from greenhouse_sim.experiment.paired import EPISODES, SCORES, run_experiment
from greenhouse_sim.services.simulator import Simulator

NAME: Final = "agc4_reference_setpoints"


def _table_text() -> str:
    return files("greenhouse_sim.baselines").joinpath(TABLE_FILE).read_text(encoding="utf-8")


def test_its_table_holds_each_hour_with_no_gap_and_its_attribution() -> None:
    """The packaged table validates: each hour of the day once, in order,
    with its three setpoints; over its period, 20 to 26 October 2024, no
    setpoint missed a moment. It carries its source's attribution and
    licence, CC BY 4.0, and its changes; and the provenance names it by
    its digest, so that a table made again otherwise is seen."""
    table = packaged_table()
    digest = hashlib.sha256(_table_text().encode("utf-8")).hexdigest()
    source = provenance(NAME).source

    assert [hour.hour for hour in table.hours] == list(range(24))
    assert all(set(hour.gaps.values()) == {0} for hour in table.hours)
    assert {name: gaps["gaps"] for name, gaps in table.coverage.items()} == {
        "heating_c": 0,
        "venting_c": 0,
        "humidity_deficit_g_m3": 0,
    }
    assert table.source["licence"] == "CC BY 4.0"
    assert table.source["citation"].startswith("Maree, S.")
    assert "Derived" in table.source["changes"]
    assert source.version is not None and digest in source.version
    assert provenance(NAME).fidelity == "proxy"


def test_a_table_that_broke_its_rule_or_lacks_an_hour_is_refused() -> None:
    held = json.loads(_table_text())

    with pytest.raises(ValidationError, match="broke their coverage rule"):
        SetpointTable.model_validate({**held, "refusals": ["heating_c misses 11.1%"]})
    with pytest.raises(ValidationError, match="each hour of the day, once"):
        SetpointTable.model_validate({**held, "hours": held["hours"][1:]})


def test_its_parameters_are_the_rules_defaults() -> None:
    """Its settings are the conventional controller's rules', GreenLight's
    bands and the controller's step and cadence, each a parameter."""
    described = {p.name: p.value for p in provenance(NAME).parameters}

    assert described == ConventionalRules().model_dump()


def test_a_humidity_deficit_is_a_relative_humidity_at_the_airs_temperature() -> None:
    """By hand, at 20 °C: Buck's saturation pressure, 611.21 Pa times
    exp((18.678 - 20/234.5) × 20/(257.14 + 20)), is 2338.34 Pa; as an ideal
    gas, 2338.34 / (461.5 × 293.15) kg m⁻³, 17.284 g m⁻³ of water at
    saturation; so a deficit of 2.2 g m⁻³ is 100 × (1 - 2.2/17.284), 87.27 %.
    No deficit is saturation; a deficit of all of it, dry air."""
    saturated = 611.21 * math.exp((18.678 - 20 / 234.5) * (20 / (257.14 + 20)))
    held = saturated / (461.5 * 293.15) * 1000

    assert saturated == pytest.approx(2338.34, abs=0.01)
    assert humidity_at_deficit_pct(2.2, 20.0) == pytest.approx(87.27, abs=0.01)
    assert humidity_at_deficit_pct(0.0, 20.0) == 100.0
    assert humidity_at_deficit_pct(held, 20.0) == pytest.approx(0.0, abs=1e-9)
    assert humidity_at_deficit_pct(2.2, 18.0) < humidity_at_deficit_pct(2.2, 20.0)


PRINCIPAL: Final = Principal(kind=PrincipalKind.POLICY, id="baseline")
# The run's start, midnight: its first decision, and the hour its day
# counts from.
START: Final = datetime(2026, 4, 15, tzinfo=UTC)
TYPES: Final = {
    "temperature_front": ObservationType.AIR_TEMPERATURE_C,
    "temperature_back": ObservationType.AIR_TEMPERATURE_C,
    "humidity_front": ObservationType.RELATIVE_HUMIDITY_PCT,
}
DEVICES: Final = {"heater": {"heats"}, "roof_vent": {"opens"}, "door": {"opens"}}


def _started() -> Agc4ReferenceSetpoints:
    context = CapabilityContext(
        run_id="run",
        epoch=0,
        greenhouse_id="house",
        principal=PRINCIPAL,
        sources=tuple(
            ObservationSource(
                source_id=sensor,
                kind=SourceKind.SENSOR,
                quantities=(ObservedQuantity(observation_type=kind, every_s=60.0),),
            )
            for sensor, kind in TYPES.items()
        ),
        devices=tuple(
            DeviceControl(device_id=device, does=frozenset(does))
            for device, does in DEVICES.items()
        ),
        targets=(),
        crops=(),
        limits=GatewayLimits(max_actions=10, max_occurrences=10),
        grants=(
            Grant(
                kinds=frozenset({ActionKind.SET_LEVEL}),
                targets=TargetSelector(devices=frozenset({"heater", "roof_vent"})),
            ),
        ),
    )
    policy = Agc4ReferenceSetpoints({}, None)
    policy.start(context, OBSERVATIONS_ONLY)
    return policy


def _decide(policy: Agc4ReferenceSetpoints, hours: float, air_c: float, rh: float) -> Decision:
    at = START + timedelta(hours=hours)
    readings = {"temperature_front": air_c, "temperature_back": air_c, "humidity_front": rh}
    return policy.decide(
        at,
        Delivery(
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
                for sensor, value in readings.items()
            )
        ),
    )


def _levels(decision: Decision) -> dict[str, float] | None:
    if isinstance(decision, Keep):
        return None
    assert isinstance(decision, Revise)
    levels = {}
    for planned in decision.actions:
        assert isinstance(planned.action, SetLevel)
        assert isinstance(planned.action.level, float)
        levels[planned.action.device_id] = planned.action.level
    return levels


def test_it_steers_to_each_hours_setpoints() -> None:
    """At each hour of the run's day, counted from its first decision, the
    table's: at its start, midnight, the air half a kelvin below the hour's
    heating setpoint, half way down the heating band, puts the heater at
    0.5; at 12:00, the air 2 K above the hour's ventilation setpoint, half
    way up venting for heat's band, puts the vents at 0.5 and the heater
    off; at 19:00, half a kelvin below that hour's lower heating setpoint,
    the heater at 0.5 again, and the vents, half closed for the cold and
    asked nothing by heat or the dry air, shut. The door, not granted, is
    never set."""
    hours = packaged_table().hours
    policy = _started()

    night = _decide(policy, 0, hours[0].heating_c - 0.5, 60.0)
    noon = _decide(policy, 12, hours[12].venting_c + 2.0, 60.0)
    evening = _decide(policy, 19, hours[19].heating_c - 0.5, 60.0)

    assert hours[19].heating_c < hours[0].heating_c < hours[12].heating_c
    assert [_levels(night), _levels(noon), _levels(evening)] == [
        {"heater": 0.5},
        {"heater": 0.0, "roof_vent": 0.5},
        {"heater": 0.5, "roof_vent": 0.0},
    ]


def test_its_humidity_line_starts_where_the_hours_deficit_puts_it() -> None:
    """At midnight, its target deficit 2.2 g m⁻³, and the air at 18.2 °C, 0.2 K
    above its heating setpoint and 1.8 K below its ventilation setpoint,
    so that neither the heater nor venting for heat asks for a step: the
    humidity line starts at 85.85 %, the relative humidity that holds that
    deficit at 18.2 °C. At 91.5 %, 5.65 % above it, venting for humidity
    asks 0.0276, a step of the vents, 0.05; GreenLight's 87 % would ask
    0.0224, none. At 90 %, 0.0210: none."""
    hours = packaged_table().hours
    policy = _started()

    assert (hours[0].heating_c, hours[0].venting_c) == (18.0, 20.0)
    assert hours[0].humidity_deficit_g_m3 == 2.2
    assert humidity_at_deficit_pct(2.2, 18.2) == pytest.approx(85.85, abs=0.01)
    assert _levels(_decide(policy, 0, 18.2, 90.0)) is None
    assert _levels(_decide(policy, 1 / 60, 18.2, 91.5)) == {"roof_vent": 0.05}


def test_it_takes_the_rules_settings_and_no_seed() -> None:
    with pytest.raises(ValidationError, match="extra"):
        Agc4ReferenceSetpoints({"heating_day_c": 19.5}, None)
    with pytest.raises(ValidationError, match="heating_band_c"):
        Agc4ReferenceSetpoints({"heating_band_c": 1.0}, None)
    with pytest.raises(ValueError, match="no seed"):
        Agc4ReferenceSetpoints({}, 1)


# Ten minutes of the climate box's cold night, as the conventional
# controller's end-to-end run: from its start, midnight, the table's hour 0.
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="baselines",
            principals=frozenset({PRINCIPAL}),
            grants=(
                Grant(
                    kinds=frozenset({ActionKind.SET_LEVEL}),
                    targets=TargetSelector(
                        devices=frozenset({"heater", "roof_vent", "side_vent", "side_vent_left"})
                    ),
                ),
            ),
        ),
    ),
)
EXPERIMENT: Final = {
    "experiment_id": "grower_proxy",
    "scenario_id": "climate_box",
    "principal": PRINCIPAL.model_dump(mode="json"),
    "end_s": 600.0,
    "conditions": [{"seed": 1}],
    "policies": [
        {"factory": "greenhouse_sim.baselines.agc4_reference_setpoints:Agc4ReferenceSetpoints"}
    ],
}


@pytest.fixture(scope="module")
def results(tmp_path_factory: pytest.TempPathFactory) -> Iterator[Path]:
    out = tmp_path_factory.mktemp("results")
    with Simulator(authorisation=AUTHORISATION) as simulator:
        run_experiment(simulator, json.dumps(EXPERIMENT).encode(), out, said=lambda _: None)
    yield out


def test_it_runs_on_the_climate_box_and_is_scored(results: Path) -> None:
    """It runs end to end, every action it gave carried out, and is scored:
    the air at 16 °C, 2 K below hour 0's heating setpoint, heats at full
    first, and heat is given."""
    record = EpisodeRecord.model_validate_json((results / EPISODES / "0.json").read_text())
    scores = EpisodeScores.model_validate_json((results / SCORES / "0.json").read_text())
    values = {(scored.name, scored.of): scored.value for scored in scores.measures}
    first = record.outcomes[0].action

    assert record.policy.identity.name == NAME
    assert scores.record_digest == record.digest
    assert all(outcome.status == OutcomeStatus.EXECUTED for outcome in record.outcomes)
    assert isinstance(first, SetLevel) and (first.device_id, first.level) == ("heater", 1.0)
    assert _number(values[("heat-given", None)]) > 0


def _number(value: MeasureValue) -> float:
    assert isinstance(value, float), value
    return value
