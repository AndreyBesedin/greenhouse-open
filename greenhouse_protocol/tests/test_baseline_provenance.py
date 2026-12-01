"""A baseline's provenance (P25.5, decision 0081): a file reads back as
written, and is refused when its fidelity and its departures disagree,
when its source is not the one its fidelity calls for, or when it names a
parameter, a reading or an action twice."""

from copy import deepcopy
from typing import Any

import pytest
from pydantic import ValidationError

from greenhouse_protocol.baseline import THE_REPOSITORY, BaselineProvenance, Fidelity
from greenhouse_protocol.benchmark import Information
from greenhouse_protocol.enums import ObservationType

# An own rule: the repository's, from its module.
OWN_RULE: dict[str, Any] = {
    "name": "thermostat",
    "version": "1",
    "factory": "baselines.thermostat:Thermostat",
    "description": "The heater on below 17.5 °C and off above 18.5 °C.",
    "source": {"citation": THE_REPOSITORY, "section": "baselines/thermostat.py"},
    "fidelity": "own_rule",
    "information": "matched",
    "parameters": [
        {"name": "setpoint_c", "value": 18.0, "unit": "°C", "source": "own choice"},
        {"name": "band_c", "value": 1.0, "unit": "K", "source": "own choice"},
    ],
    "reads": ["air_temperature_c"],
    "gives": [{"kind": "set_level", "does": "heats"}],
    "reference_test": "tests/test_thermostat.py::test_its_levels_on_a_hand_made_series",
}
# A rule adapted from a publication's code, with its departures.
ADAPTED: dict[str, Any] = OWN_RULE | {
    "fidelity": "adapted",
    "source": {
        "citation": "A rule-based controller, as its authors' code runs it",
        "address": "https://example.org/controls.json",
        "licence": "BSD-3-Clause-Clear",
        "version": "1.0",
        "section": "controls.json, its heating line",
    },
    "departures": ["its proportional band switched, not smoothed"],
}


def _with(base: dict[str, Any], **changes: Any) -> dict[str, Any]:
    return deepcopy(base) | changes


def test_a_provenance_reads_back_as_written() -> None:
    for given in (OWN_RULE, ADAPTED):
        provenance = BaselineProvenance.model_validate(given)

        assert BaselineProvenance.model_validate_json(provenance.model_dump_json()) == provenance
    adapted = BaselineProvenance.model_validate(ADAPTED)
    assert adapted.fidelity == Fidelity.ADAPTED
    assert adapted.information == Information.MATCHED
    assert adapted.reads == (ObservationType.AIR_TEMPERATURE_C,)
    assert adapted.provenance_version == 1


@pytest.mark.parametrize(
    "given",
    [
        _with(OWN_RULE, departures=["none to speak of"]),
        _with(ADAPTED, departures=[]),
        _with(ADAPTED, fidelity="exact"),
        _with(ADAPTED, fidelity="proxy"),
    ],
)
def test_its_departures_are_listed_exactly_when_it_is_adapted(given: dict[str, Any]) -> None:
    with pytest.raises(ValidationError, match="departures exactly when adapted"):
        BaselineProvenance.model_validate(given)


def test_its_source_is_the_repository_exactly_when_it_is_an_own_rule() -> None:
    with pytest.raises(ValidationError, match="exactly when it is an own"):
        BaselineProvenance.model_validate(_with(OWN_RULE, source=ADAPTED["source"]))
    with pytest.raises(ValidationError, match="exactly when it is an own"):
        BaselineProvenance.model_validate(_with(ADAPTED, source=OWN_RULE["source"]))


@pytest.mark.parametrize("left_out", ["address", "licence"])
def test_a_source_outside_the_repository_gives_its_address_and_licence(left_out: str) -> None:
    source = {key: value for key, value in ADAPTED["source"].items() if key != left_out}
    with pytest.raises(ValidationError, match="its address and licence"):
        BaselineProvenance.model_validate(_with(ADAPTED, source=source))


@pytest.mark.parametrize(
    ("field", "named"),
    [
        ("parameters", OWN_RULE["parameters"][:1] * 2),
        ("reads", ["air_temperature_c", "air_temperature_c"]),
        ("gives", OWN_RULE["gives"] * 2),
    ],
)
def test_it_names_each_parameter_reading_and_action_once(field: str, named: list[Any]) -> None:
    with pytest.raises(ValidationError, match="more than once"):
        BaselineProvenance.model_validate(_with(OWN_RULE, **{field: named}))


@pytest.mark.parametrize(
    ("field", "value"),
    [
        ("reference_test", "test_its_levels_on_a_hand_made_series"),
        ("reference_test", "tests/test_thermostat.py"),
        ("factory", "baselines.thermostat.Thermostat"),
        ("information", "clairvoyant"),
        ("fidelity", "faithful"),
    ],
)
def test_a_field_out_of_its_form_is_refused(field: str, value: str) -> None:
    with pytest.raises(ValidationError, match=field):
        BaselineProvenance.model_validate(_with(OWN_RULE, **{field: value}))


def test_a_parameter_is_a_finite_number() -> None:
    parameter = {"name": "setpoint_c", "value": float("inf"), "unit": "°C", "source": "own"}
    with pytest.raises(ValidationError, match="finite"):
        BaselineProvenance.model_validate(_with(OWN_RULE, parameters=[parameter]))
