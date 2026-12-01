"""A benchmark as a file (P25.4, decision 0081), and a goal's hours (the
capability context's version 2): a benchmark reads back as written, its
digest is its JSON's and moves with any field, and its file is refused
when its measures, goals, prices, conditions, budgets or references
disagree."""

from copy import deepcopy
from datetime import date
from typing import Any

import pytest
from pydantic import ValidationError

from greenhouse_protocol.actions import ActionKind
from greenhouse_protocol.authorisation import Grant
from greenhouse_protocol.benchmark import (
    Benchmark,
    BenchmarkMeasure,
    MeasureNamed,
    MeasureRole,
    packaged_measures,
    read_benchmark,
)
from greenhouse_protocol.budget import (
    OBSERVATIONS_ONLY,
    ForecastProvider,
    ForecastUncertainty,
    InformationBasis,
    InformationBudget,
)
from greenhouse_protocol.context import (
    CAPABILITY_CONTEXT_VERSION,
    CapabilityContext,
    DailyHours,
    Goal,
)
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.experiment import Condition
from greenhouse_protocol.plan import Principal, PrincipalKind

HOUR_S = 3600.0
DAY_HOURS = {"from_s": 7 * HOUR_S, "to_s": 19 * HOUR_S}
NIGHT_HOURS = {"from_s": 19 * HOUR_S, "to_s": 7 * HOUR_S}
COMPARED, REPORTED = MeasureRole.COMPARED, MeasureRole.REPORTED
# Every packaged measure at version 1, the harvest reported.
MEASURES: list[dict[str, Any]] = [
    {
        "measure": {"name": m.name, "version": m.version},
        "role": "reported" if m.name == "harvest" else "compared",
    }
    for m in packaged_measures()
]
SOURCE = {"citation": "the benchmark's own statement", "date": "2026-12-01"}
PERFECT_FORECAST = InformationBudget(
    budget_id="perfect_weather",
    forecasts=(
        ForecastProvider(
            provider_id="the_weather_to_come",
            version="1",
            basis=InformationBasis.PRIVILEGED,
            quantities=frozenset({ObservationType.OUTSIDE_AIR_TEMPERATURE_C}),
            issued_every_s=3600.0,
            horizon_s=86400.0,
            uncertainty=ForecastUncertainty.NONE,
        ),
    ),
    oracle=True,
)


def _benchmark(**changed: Any) -> dict[str, Any]:
    """A benchmark's file as JSON-like fields, each changed as given."""
    fields: dict[str, Any] = {
        "name": "climate-spring",
        "version": 1,
        "benchmark_class": "climate",
        "description": "The house's air through a spring week.",
        "scenario": {
            "scenario_id": "benchmark_greenhouse",
            "layout": "default",
            "models": [{"part": "house_air", "model": "grid", "version": 1}],
        },
        "conditions": {
            "tuning": [{"seed": 1}, {"seed": 2}],
            "held_out": [{"seed": 101}, {"seed": 102, "weather": "cold_spring_day"}],
        },
        "episodes": {
            "end_s": 7 * 86400.0,
            "warm_up_s": 86400.0,
            "observations_every_s": 60.0,
            "cadence": {"least_s": 60.0, "most_s": 3600.0},
            "compute_budget_s": 10.0,
            "budget": OBSERVATIONS_ONLY.model_dump(mode="json"),
        },
        "principal": {"kind": "policy", "id": "climate_policy"},
        "grants": [{"kinds": ["set_level"]}],
        "goals": [
            {
                "goal": {
                    "goal_id": "air-temperature-by-day",
                    "description": "The air between 18 and 26 °C by day.",
                    "unit": "°C",
                    "sense": "within",
                    "low": 18.0,
                    "high": 26.0,
                    "hours": DAY_HOURS,
                },
                "tolerance": 2.0,
            },
            {
                "goal": {
                    "goal_id": "air-temperature-by-night",
                    "description": "The air between 15 and 22 °C by night.",
                    "unit": "°C",
                    "sense": "within",
                    "low": 15.0,
                    "high": 22.0,
                    "hours": NIGHT_HOURS,
                },
                "tolerance": 2.0,
            },
            {
                "goal": {
                    "goal_id": "air-humidity",
                    "description": "The air's relative humidity below 90 %.",
                    "unit": "%",
                    "sense": "within",
                    "high": 90.0,
                },
                "tolerance": 5.0,
            },
            {
                "goal": {
                    "goal_id": "heat",
                    "description": "As little heat as will do.",
                    "unit": "MJ m⁻²",
                    "sense": "minimise",
                },
            },
        ],
        "prices": [
            {
                "price_id": "heat",
                "value": 0.012,
                "unit": "EUR MJ⁻¹",
                "description": "Heat from natural gas.",
                "source": {
                    "citation": "a gas price",
                    "address": "https://example.org",
                    "date": "2026-11-01",
                },
                "inputs": [
                    {"name": "gas", "value": 0.4, "unit": "EUR m⁻³", "source": SOURCE},
                ],
            },
            *(
                {
                    "price_id": price_id,
                    "value": 0.01,
                    "unit": "EUR m⁻² per unit-hour",
                    "description": "A penalty.",
                    "convention": True,
                    "source": SOURCE,
                }
                for price_id in (
                    "temperature-by-day-penalty",
                    "temperature-by-night-penalty",
                    "humidity-penalty",
                )
            ),
        ],
        "measures": MEASURES,
        "references": [
            {
                "reference_id": "controller_loops",
                "information": "privileged",
                "description": "The house's own controller, reading its true air.",
                "scenario": {
                    "scenario_id": "benchmark_greenhouse_loops",
                    "layout": "default",
                    "models": [
                        {"part": "house_air", "model": "grid", "version": 1},
                        {"part": "controller", "model": "loops", "version": 1},
                    ],
                },
            },
            {
                "reference_id": "economic_nmpc",
                "information": "oracle",
                "description": "A published controller, given the weather to come.",
                "budget": PERFECT_FORECAST.model_dump(mode="json"),
                "compute_budget_s": 60.0,
            },
        ],
    }
    fields.update(changed)
    # Its own copy, so that a field changed in one is changed in no other.
    return deepcopy(fields)


def _changed(path: str, value: Any) -> dict[str, Any]:
    """The benchmark with one field at a dotted path changed."""
    fields = _benchmark()
    *parents, last = path.split(".")
    at: Any = fields
    for part in parents:
        at = at[int(part)] if isinstance(at, list) else at[part]
    if isinstance(at, list):
        at[int(last)] = value
    else:
        at[last] = value
    return fields


def test_a_benchmark_reads_back_as_written_and_is_one() -> None:
    benchmark = Benchmark.model_validate(_benchmark())
    assert benchmark.refusals() == ()
    again = read_benchmark(benchmark.model_dump_json())
    assert again == benchmark
    assert again.digest == benchmark.digest
    assert benchmark.named.digest == benchmark.digest
    assert benchmark.price_values()["heat"] == 0.012
    by_night = benchmark.goal("air-temperature-by-night")
    assert by_night is not None and by_night.goal.hours == DailyHours(**NIGHT_HOURS)


@pytest.mark.parametrize(
    ("path", "value"),
    [
        ("version", 2),
        ("episodes.warm_up_s", 2 * 86400.0),
        ("conditions.held_out.0", {"seed": 103}),
        ("goals.2.tolerance", 4.0),
        ("prices.0.value", 0.02),
        ("measures.0.role", "reported"),
    ],
)
def test_any_field_changed_gives_another_digest(path: str, value: Any) -> None:
    assert (
        Benchmark.model_validate(_changed(path, value)).digest
        != Benchmark.model_validate(_benchmark()).digest
    )


def test_each_policys_context_is_given_its_goals_with_their_hours() -> None:
    goals = Benchmark.model_validate(_benchmark()).context_goals()
    assert [goal.goal_id for goal in goals] == [
        "air-temperature-by-day",
        "air-temperature-by-night",
        "air-humidity",
        "heat",
    ]
    assert goals[0].hours == DailyHours(**DAY_HOURS)
    assert goals[2].hours is None


@pytest.mark.parametrize(
    ("measures", "refused"),
    [
        (
            [*MEASURES, {"measure": {"name": "heat-given", "version": 9}, "role": "compared"}],
            "no measure 'heat-given' at version 9 is defined",
        ),
        (
            [
                *(m for m in MEASURES if m["measure"]["name"] != "harvest"),
                {"measure": {"name": "harvest", "version": 1}, "role": "compared"},
            ],
            "does not take 'harvest', of the crop class, as compared",
        ),
    ],
)
def test_a_benchmark_naming_a_measure_it_may_not_is_refused(
    measures: list[dict[str, Any]], refused: str
) -> None:
    refusals = Benchmark.model_validate(_benchmark(measures=measures)).refusals()
    assert any(refused in refusal for refusal in refusals), refusals


def test_a_measure_against_a_goal_the_benchmark_does_not_state_is_refused() -> None:
    fields = _benchmark()
    fields["goals"] = [g for g in fields["goals"] if g["goal"]["goal_id"] != "air-humidity"]
    assert Benchmark.model_validate(fields).refusals() == tuple(
        f"{name!r} is scored against constraint 'air-humidity', which the benchmark does not state"
        for name in ("hours-humidity-above-limit", "humidity-above-limit")
    )


def test_a_priced_score_at_a_price_the_benchmark_does_not_state_is_refused() -> None:
    fields = _benchmark()
    fields["prices"] = [p for p in fields["prices"] if p["price_id"] != "humidity-penalty"]
    assert Benchmark.model_validate(fields).refusals() == (
        "'priced-score' weighs at price 'humidity-penalty', which the benchmark does not state",
    )


@pytest.mark.parametrize(
    ("path", "value", "message"),
    [
        ("conditions.held_out.0", {"seed": 1}, "names conditions more than once"),
        ("episodes.warm_up_s", 7 * 86400.0, "warm-up ends before the episode does"),
        ("episodes.cadence", {"least_s": 600.0, "most_s": 60.0}, "bounds end below"),
        (
            "episodes.budget",
            PERFECT_FORECAST.model_dump(mode="json"),
            "every matched policy is given gives no truth",
        ),
        ("goals.0.tolerance", None, "tolerance exactly when it is a constraint"),
        ("goals.3.tolerance", 1.0, "tolerance exactly when it is a constraint"),
        ("prices.1", {**_benchmark()["prices"][1], "price_id": "heat"}, "names prices more"),
        ("references.0.information", "matched", "a matched policy is no reference"),
        ("references.1.budget", None, "an oracle exactly when its budget gives the truth"),
        ("references.0.budget", PERFECT_FORECAST.model_dump(mode="json"), "an oracle exactly"),
        (
            "scenario.models",
            [{"part": "house_air", "model": "grid", "version": 1}] * 2,
            "names a scenario's parts more than once",
        ),
        ("benchmark_version", 2, "benchmark_version"),
    ],
)
def test_a_benchmark_whose_parts_disagree_is_refused(path: str, value: Any, message: str) -> None:
    with pytest.raises(ValidationError, match=message):
        Benchmark.model_validate(_changed(path, value))


def test_a_benchmark_measure_is_named_by_name_and_version() -> None:
    named = BenchmarkMeasure(measure=MeasureNamed(name="heat-given", version=1), role=COMPARED)
    assert named.model_dump(mode="json") == {
        "measure": {"name": "heat-given", "version": 1},
        "role": "compared",
    }


# A goal's hours, and the context's version.


@pytest.mark.parametrize(
    ("hours", "at_s", "holds"),
    [
        (DAY_HOURS, 7 * HOUR_S, True),
        (DAY_HOURS, 19 * HOUR_S, False),
        (DAY_HOURS, 3 * HOUR_S, False),
        (NIGHT_HOURS, 19 * HOUR_S, True),
        (NIGHT_HOURS, 23.5 * HOUR_S, True),
        (NIGHT_HOURS, 0.0, True),
        (NIGHT_HOURS, 7 * HOUR_S, False),
        (NIGHT_HOURS, 12 * HOUR_S, False),
    ],
)
def test_a_goals_hours_hold_from_their_start_to_their_end_past_midnight_too(
    hours: dict[str, float], at_s: float, holds: bool
) -> None:
    assert DailyHours(**hours).holds_at(at_s) is holds


@pytest.mark.parametrize(
    ("hours", "message"),
    [
        ({"from_s": 7 * HOUR_S, "to_s": 7 * HOUR_S}, "end where they start"),
        ({"from_s": -1.0, "to_s": 7 * HOUR_S}, "greater than or equal to 0"),
        ({"from_s": 0.0, "to_s": 86400.0}, "less than 86400"),
    ],
)
def test_hours_that_are_no_part_of_a_day_are_refused(hours: dict[str, float], message: str) -> None:
    with pytest.raises(ValidationError, match=message):
        DailyHours(**hours)


def test_a_context_at_version_2_gives_each_goal_its_hours() -> None:
    goal = Goal(
        goal_id="air-temperature-by-night",
        description="The air between 15 and 22 °C by night.",
        unit="°C",
        sense="within",
        low=15.0,
        high=22.0,
        hours=DailyHours(**NIGHT_HOURS),
    )
    context = CapabilityContext(
        run_id="run",
        epoch=0,
        greenhouse_id="house",
        principal=Principal(kind=PrincipalKind.POLICY, id="climate_policy"),
        sources=(),
        devices=(),
        targets=(),
        crops=(),
        limits={"max_actions": 10, "max_occurrences": 10},
        grants=(Grant(kinds=frozenset({ActionKind.SET_LEVEL})),),
        goals=(goal,),
    )
    assert CAPABILITY_CONTEXT_VERSION == 2
    written = context.model_dump(mode="json")
    assert written["context_version"] == 2
    assert written["goals"][0]["hours"] == NIGHT_HOURS
    assert CapabilityContext.model_validate_json(context.model_dump_json()) == context
    with pytest.raises(ValidationError, match="context_version"):
        CapabilityContext.model_validate({**written, "context_version": 1})


def test_a_benchmarks_conditions_are_the_records_conditions() -> None:
    benchmark = Benchmark.model_validate(_benchmark())
    assert benchmark.conditions.held_out[1] == Condition(seed=102, weather="cold_spring_day")
    assert benchmark.prices[0].source.date == date(2026, 11, 1)
