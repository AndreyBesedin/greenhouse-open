"""The weather to come (P25.9, decision 0061): an oracle's forecaster,
the run's own weather as it will be, issued every 15 minutes for the next
6 hours; built by the runner for a budget that names it, and served by the
port as the budget names it, to an oracle's budget alone."""

from datetime import UTC, datetime, timedelta
from typing import ClassVar, Final

import pytest
from greenhouse_protocol.actions import ActionKind
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup, Grant
from greenhouse_protocol.budget import (
    OBSERVATIONS_ONLY,
    InformationBudget,
)
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.forecast import Forecast
from greenhouse_protocol.plan import Principal, PrincipalKind
from pydantic import JsonValue

from greenhouse_sim.experiment import Episode, record_episode
from greenhouse_sim.experiment.oracles import (
    FORECAST,
    HORIZON_S,
    ISSUED_EVERY_S,
    STEP_S,
    WEATHER_TRUTH_ID,
    WeatherTruth,
    forecasters_for,
)
from greenhouse_sim.services.forecasts import PERSISTENCE, persistence_budget
from greenhouse_sim.services.scenarios import DEFAULT_WEATHER
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.services.weather import run_weather_at
from greenhouse_sim.units import HOUR_S

START: Final = datetime(2026, 4, 14, 22, tzinfo=UTC)
ORACLE: Final = InformationBudget(
    budget_id="the-weather-to-come", forecasts=(WeatherTruth.provider,), oracle=True
)
POLICY: Final = Principal(kind=PrincipalKind.POLICY, id="oracle")


def _truth(scenario_id: str = "benchmark_greenhouse", end_s: float = 2 * 86400.0) -> WeatherTruth:
    with Simulator() as simulator:
        return WeatherTruth(run_weather_at(simulator.catalogue, scenario_id), end_s)


def test_each_issue_forecasts_the_next_six_hours_in_quarter_hours_at_their_middle() -> None:
    truth = _truth()
    with Simulator() as simulator:
        weather_at = run_weather_at(simulator.catalogue, "benchmark_greenhouse", DEFAULT_WEATHER)
    issued = truth.issue_due((), start=START, greenhouse_id="house", after=None, until=START)
    # The first issue, at the run's start: 24 steps of each quantity.
    assert len(issued) == 24 * len(FORECAST)
    assert {f.issued_at for f in issued} == {START}
    steps = sorted({(f.valid_from, f.valid_until) for f in issued})
    assert steps[0] == (START, START + timedelta(seconds=STEP_S))
    assert steps[-1][1] == START + timedelta(seconds=HORIZON_S)
    # Each step's value is the weather's at its middle.
    by = {(f.quantity, f.valid_from): f.value for f in issued}
    for step in (0, 7, 23):
        middle = step * STEP_S + STEP_S / 2
        weather = weather_at(middle)
        at = START + timedelta(seconds=step * STEP_S)
        assert by[(ObservationType.OUTSIDE_AIR_TEMPERATURE_C, at)] == weather.air_temperature_c
        assert by[(ObservationType.OUTSIDE_GLOBAL_RADIATION_W_M2, at)] == (
            weather.global_radiation_w_m2
        )


def test_it_issues_every_quarter_hour_once_each() -> None:
    truth = _truth()
    hour = START + timedelta(seconds=HOUR_S)
    first = truth.issue_due((), start=START, greenhouse_id="house", after=None, until=hour)
    # At 0, 15, 30, 45 and 60 minutes.
    assert sorted({f.issued_at for f in first}) == [
        START + timedelta(seconds=k * ISSUED_EVERY_S) for k in range(5)
    ]
    later = truth.issue_due(
        (), start=START, greenhouse_id="house", after=hour, until=hour + timedelta(minutes=20)
    )
    assert {f.issued_at for f in later} == {hour + timedelta(seconds=ISSUED_EVERY_S)}
    assert not {f.forecast_id for f in first} & {f.forecast_id for f in later}


def test_it_forecasts_nothing_past_the_runs_end() -> None:
    truth = _truth(end_s=HOUR_S)
    issued = truth.issue_due((), start=START, greenhouse_id="house", after=None, until=START)
    assert max(f.valid_until for f in issued) == START + timedelta(seconds=HOUR_S)


def test_a_budget_is_served_the_forecasters_it_names_and_no_others() -> None:
    weather_at = _truth()._weather_at
    assert forecasters_for(OBSERVATIONS_ONLY, weather_at, HOUR_S) == ()
    persisted = persistence_budget(frozenset({ObservationType.OUTSIDE_AIR_TEMPERATURE_C}))
    assert forecasters_for(persisted, weather_at, HOUR_S) == (PERSISTENCE,)
    (served,) = forecasters_for(ORACLE, weather_at, HOUR_S)
    assert isinstance(served, WeatherTruth)


class Reads:
    """Keeps everything, and keeps the forecasts it was delivered."""

    identity: Final = PolicyIdentity(name="reads", version="1")
    decide_every_s: Final = 1800.0
    delivered: ClassVar[list[Forecast]] = []

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None: ...

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        Reads.delivered.clear()

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        Reads.delivered.extend(delivered.forecasts)
        return Keep()

    def stop(self) -> None: ...


@pytest.mark.parametrize("budget", [ORACLE, OBSERVATIONS_ONLY], ids=["oracle", "matched"])
def test_an_oracles_policy_is_delivered_the_weather_to_come_and_a_matched_one_none(
    budget: InformationBudget,
) -> None:
    authorisation = AuthorisationConfig(
        version=1,
        groups=(
            AuthorisationGroup(
                group_id="policies",
                principals=frozenset({POLICY}),
                grants=(Grant(kinds=frozenset({ActionKind.SET_LEVEL})),),
            ),
        ),
    )
    episode = Episode(
        scenario_id="climate_box",
        policy=Reads({}, None),
        principal=POLICY,
        end_s=HOUR_S,
        budget=budget,
    )
    with Simulator(authorisation=authorisation) as simulator:
        record = record_episode(simulator, episode)
    if budget is OBSERVATIONS_ONLY:
        assert Reads.delivered == []
        return
    # Decisions at 0, 30 and 60 minutes, through the episode's end: by the
    # last, the issues of every quarter hour from 0 to 60 minutes.
    assert {f.provider_id for f in Reads.delivered} == {WEATHER_TRUTH_ID}
    assert len({f.issued_at for f in Reads.delivered}) == 5
    assert record.policy.budget == ORACLE
    assert sum(d.delivered.forecasts.count for d in record.trace) == len(Reads.delivered)


def test_the_first_benchmarks_oracle_is_given_the_weather_to_come_as_it_names_it() -> None:
    from greenhouse_sim.benchmarks import packaged_benchmark

    oracle = packaged_benchmark("climate-spring", 1).reference("economic-nmpc")
    assert oracle is not None and oracle.budget is not None
    (wanted,) = oracle.budget.forecasts
    assert wanted == WeatherTruth.provider
