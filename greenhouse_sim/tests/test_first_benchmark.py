"""The first benchmark (P25.4, decision 0081): packaged and frozen, its
scenario and references the runs they name, its heat priced from its stated
inputs; an experiment that departs from it refused, naming each departure;
and an experiment on a benchmark giving each policy's context its goals,
its record naming them, and its scores naming the benchmark, each measure
over its window after the warm-up and its goal's hours."""

import json
from datetime import datetime
from itertools import pairwise
from pathlib import Path
from typing import Any, ClassVar, Final

import pytest
from greenhouse_protocol.actions import ActionKind, SetLevel
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup, Grant
from greenhouse_protocol.benchmark import (
    Benchmark,
    BenchmarkEpisodes,
    BenchmarkScenario,
    CadenceBounds,
    EpisodeScores,
    MeasureScored,
)
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext, Goal
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.experiment import Condition, EpisodeRecord, ModelRan
from greenhouse_protocol.measuring import priced_value
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.plan import Asap, PlannedAction, Principal
from pydantic import JsonValue

from greenhouse_sim.benchmarks import benchmark_named, packaged_benchmark, packaged_benchmarks
from greenhouse_sim.evaluation.experiment_directory import EPISODES, SCORES
from greenhouse_sim.evaluation.scoring import score_episode
from greenhouse_sim.experiment.paired import check_record, run_experiment, score_experiment
from greenhouse_sim.services.scenarios import run_manifest
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.units import HOUR_S

FIRST: Final = packaged_benchmark("climate-spring", 1)
PRINCIPAL: Final = FIRST.principal


def _authorised(principal: Principal, *grants: Grant) -> AuthorisationConfig:
    return AuthorisationConfig(
        version=1,
        groups=(
            AuthorisationGroup(
                group_id="policies", principals=frozenset({principal}), grants=grants
            ),
        ),
    )


AUTHORISATION: Final = _authorised(PRINCIPAL, *FIRST.grants)


def _experiment(on: Benchmark = FIRST, **changed: Any) -> dict[str, Any]:
    """An experiment on the benchmark `on`, its own in every field, but those
    changed."""
    fields: dict[str, Any] = {
        "experiment_id": "on_the_benchmark",
        "scenario_id": on.scenario.scenario_id,
        "principal": on.principal.model_dump(mode="json"),
        "end_s": on.episodes.end_s,
        "conditions": [c.model_dump(mode="json") for c in on.conditions.tuning[:2]],
        "policies": [{"factory": f"{__name__}:Keeps"}],
        "compute_budget_s": on.episodes.compute_budget_s,
        "budget": on.episodes.budget.model_dump(mode="json"),
        "benchmark": on.named.model_dump(mode="json"),
    }
    fields.update(changed)
    return fields


def _refusal(
    tmp_path: Path, experiment: dict[str, Any], authorisation: AuthorisationConfig = AUTHORISATION
) -> str:
    """Why the runner refuses `experiment`, before any episode runs."""
    with Simulator(authorisation=authorisation) as simulator, pytest.raises(ValueError) as refused:
        run_experiment(simulator, json.dumps(experiment).encode(), tmp_path / "results")
    assert not (tmp_path / "results").exists()
    return str(refused.value)


class Keeps:
    """Keeps everything, and keeps the goals its context gave it."""

    identity: Final = PolicyIdentity(name="keeps", version="1")
    decide_every_s: ClassVar[float] = 1800.0
    given: ClassVar[list[tuple[Goal, ...]]] = []
    # How often its context says the front thermometer is delivered, and
    # the readings of it it was given.
    every: ClassVar[list[set[float | None]]] = []
    readings: ClassVar[list[Observation]] = []

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None: ...

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        Keeps.given.append(context.goals)
        Keeps.every.append(
            {
                q.every_s
                for source in context.sources
                if source.source_id == "temperature_front"
                for q in source.quantities
            }
        )
        Keeps.readings.clear()

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        Keeps.readings.extend(
            r for r in delivered.observations if r.sensor_id == "temperature_front"
        )
        return Keep()

    def stop(self) -> None: ...


class Hasty(Keeps):
    """Decides every 30 s, faster than any benchmark's cadence here."""

    decide_every_s: ClassVar[float] = 30.0


class Warms(Keeps):
    """Its heater on for the first hour, then off: heat in the warm-up
    alone."""

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._principal = context.principal
        self._heater = next(d.device_id for d in context.devices if "heats" in d.does)
        self._first: datetime | None = None

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        # By the run's clock, from its first decision, at its start: a run
        # starts at its local midnight, not at UTC's.
        self._first = self._first or at
        level = 1.0 if (at - self._first).total_seconds() < HOUR_S else 0.0
        action = SetLevel(device_id=self._heater, level=level)
        planned = PlannedAction(
            action_id=f"heater_{at:%H%M}", action=action, timing=Asap(), proposed_by=self._principal
        )
        return Revise(actions=(planned,))


# The packaged benchmark.


def test_the_first_benchmark_is_packaged_and_is_one() -> None:
    assert FIRST in packaged_benchmarks()
    assert FIRST.refusals() == ()
    assert benchmark_named(FIRST.named) is FIRST
    assert [goal.goal_id for goal in FIRST.context_goals()] == [
        "air-temperature-by-day",
        "air-temperature-by-night",
        "air-humidity",
        "heat",
    ]
    # Its heater, roof vents and fans the policy's; its door, which a
    # context cannot tell from a vent, not.
    ((granted,),) = [(grant.targets,) for grant in FIRST.grants]
    assert granted is not None
    assert granted.devices == frozenset(
        {"heater", "roof_vent_1", "roof_vent_2", "roof_vent_3", "fan_left", "fan_right"}
    )
    # Ten held-out conditions, none tuned on.
    assert len(FIRST.conditions.held_out) == 10
    assert not set(FIRST.conditions.held_out) & set(FIRST.conditions.tuning)


def _models(scenario_id: str) -> tuple[ModelRan, ...]:
    with Simulator() as simulator:
        manifest = run_manifest(simulator.catalogue, scenario_id)
    return tuple(
        ModelRan(part=part, model=ran.model, version=ran.version)
        for part, ran in manifest.models.items()
    )


def test_its_scenario_and_references_name_the_models_their_runs_run() -> None:
    assert FIRST.scenario.models == _models("benchmark_greenhouse")
    loops = FIRST.reference("controller-loops")
    assert loops is not None and loops.scenario is not None
    assert loops.scenario.models == _models("benchmark_greenhouse_loops")
    # The house is the whole house, and nothing runs it but the policy.
    parts = {model.part: model.model for model in FIRST.scenario.models}
    assert parts["house_air"] == "whole_house"
    assert parts["controller"] == "none"


def test_its_heat_is_priced_from_its_stated_inputs() -> None:
    heat = next(price for price in FIRST.prices if price.price_id == "heat")
    gas, calorific, burnt = (given.value for given in heat.inputs)
    # EUR per kWh of gas, MJ in a m³ of it, m³ of it for a GJ of heat.
    assert heat.value == round(gas * calorific / 3.6 * burnt / 1000.0, 5) == 0.02508
    assert not heat.convention
    penalties = [price for price in FIRST.prices if price.price_id != "heat"]
    assert all(price.convention for price in penalties)


def test_its_penalties_outweigh_holding_the_band_with_heat_at_half_their_price() -> None:
    """Some 0.06 MJ m⁻² holds the shut house a kelvin warmer for an hour: a
    kelvin-hour outside the band costs about twenty times that heat, and
    more than five times it at half its penalty, the least the report
    ranks at, or a policy would pay less to let the house go cold (Morcego
    et al., 2023)."""
    heat = FIRST.price_values()["heat"]
    for penalty in ("temperature-by-day-penalty", "temperature-by-night-penalty"):
        assert FIRST.price_values()[penalty] == pytest.approx(20 * 0.06 * heat, rel=0.01)
        assert 0.5 * FIRST.price_values()[penalty] > 5 * 0.06 * heat


# An experiment that departs from its benchmark.


def test_an_experiment_that_is_the_benchmarks_own_departs_from_nothing(tmp_path: Path) -> None:
    """Refused only for a reason other than a departure: here, its files'
    directory is not empty."""
    (tmp_path / "results").mkdir()
    (tmp_path / "results" / "there").write_text("")
    experiment = json.dumps(_experiment()).encode()
    with Simulator(authorisation=AUTHORISATION) as simulator, pytest.raises(ValueError) as refused:
        run_experiment(simulator, experiment, tmp_path / "results")
    assert "holds files already" in str(refused.value)


@pytest.mark.parametrize(
    ("changed", "departure"),
    [
        ({"scenario_id": "reference_greenhouse"}, "its scenario is 'reference_greenhouse'"),
        ({"layout": "another"}, "its layout is 'another', not 'default'"),
        ({"end_s": HOUR_S}, "its episodes end at 3600 s, not 604800 s"),
        ({"compute_budget_s": 60.0}, "its compute budget is 60 s, not 10 s"),
        ({"compute_budget_s": None}, "its compute budget is none, not 10 s"),
        (
            {"budget": {"budget_id": "another"}},
            "its information budget is 'another', not 'observations_only'",
        ),
        (
            {"principal": {"kind": "policy", "id": "another"}},
            "its principal is 'another', not 'climate_policy'",
        ),
        ({"conditions": [{"seed": 1}, {"seed": 101}]}, "its conditions are neither"),
        ({"conditions": [{"seed": 101}]}, "its conditions are neither"),
        ({"conditions": [{"seed": 999}]}, "its conditions are neither"),
        (
            {
                "conditions": [
                    c.model_dump(mode="json") for c in reversed(FIRST.conditions.held_out)
                ]
            },
            "its conditions are neither",
        ),
        ({"reference": "another"}, "the benchmark has no reference 'another'"),
        (
            {"scenario_id": "benchmark_greenhouse", "reference": "controller-loops"},
            "its scenario is 'benchmark_greenhouse', not 'benchmark_greenhouse_loops'",
        ),
        ({"reference": "economic-nmpc"}, "not 'the-weather-to-come'"),
    ],
)
def test_an_experiment_departing_from_its_benchmark_is_refused_naming_it(
    tmp_path: Path, changed: dict[str, Any], departure: str
) -> None:
    refused = _refusal(tmp_path, _experiment(**changed))
    assert refused.startswith("the experiment departs from benchmark 'climate-spring' version 1: ")
    assert departure in refused


def test_each_departure_is_named(tmp_path: Path) -> None:
    refused = _refusal(tmp_path, _experiment(end_s=HOUR_S, compute_budget_s=1.0))
    assert "its episodes end at 3600 s" in refused and "its compute budget is 1 s" in refused


def test_a_reference_that_states_its_own_runs_as_it_states() -> None:
    """The privileged reference runs on its own scenario, the oracle on its
    own budget: each departs from nothing as itself."""
    from greenhouse_sim.experiment.paired import Experiment, departures_from

    loops = Experiment.model_validate(
        _experiment(scenario_id="benchmark_greenhouse_loops", reference="controller-loops")
    )
    oracle = FIRST.reference("economic-nmpc")
    assert oracle is not None and oracle.budget is not None
    nmpc = Experiment.model_validate(
        _experiment(reference="economic-nmpc", budget=oracle.budget.model_dump(mode="json"))
    )
    with Simulator(authorisation=AUTHORISATION) as simulator:
        assert departures_from(simulator, loops, FIRST) == ()
        assert departures_from(simulator, nmpc, FIRST) == ()
        held_out = Experiment.model_validate(
            _experiment(conditions=[c.model_dump(mode="json") for c in FIRST.conditions.held_out])
        )
        assert departures_from(simulator, held_out, FIRST) == ()


def test_a_principal_granted_other_than_the_benchmarks_grants_is_refused(tmp_path: Path) -> None:
    more = _authorised(
        PRINCIPAL, Grant(kinds=frozenset({ActionKind.SET_LEVEL, ActionKind.HARVEST}))
    )
    assert "is granted other than the benchmark's grants" in _refusal(
        tmp_path, _experiment(), authorisation=more
    )


def test_an_experiment_naming_a_benchmark_by_another_digest_is_refused(tmp_path: Path) -> None:
    named = {**FIRST.named.model_dump(mode="json"), "digest": "0" * 64}
    assert "it is not the one named" in _refusal(tmp_path, _experiment(benchmark=named))
    unknown = {**FIRST.named.model_dump(mode="json"), "version": 9}
    assert "there is no benchmark 'climate-spring' at version 9" in _refusal(
        tmp_path, _experiment(benchmark=unknown)
    )


def test_a_reference_is_a_benchmarks() -> None:
    from greenhouse_sim.experiment.paired import Experiment

    with pytest.raises(ValueError, match="runs as a reference of the benchmark it names"):
        Experiment.model_validate(_experiment(benchmark=None, reference="controller-loops"))


# An experiment on a benchmark: a short one, on the climate box.


def _short() -> Benchmark:
    """The first benchmark on the climate box for nine hours, its first hour
    its warm-up: its night's measures over 1 h to 7 h, its day's over 7 h
    to 9 h. Its policies decide every 10 to 60 minutes."""
    return FIRST.model_copy(
        update={
            "name": "climate-box-test",
            "scenario": BenchmarkScenario(
                scenario_id="climate_box", layout="default", models=_models("climate_box")
            ),
            "conditions": FIRST.conditions.model_copy(
                update={"tuning": (Condition(),), "held_out": (Condition(seed=5),)}
            ),
            "episodes": BenchmarkEpisodes(
                end_s=9 * HOUR_S,
                warm_up_s=HOUR_S,
                observations_every_s=60.0,
                cadence=CadenceBounds(least_s=600.0, most_s=HOUR_S),
                compute_budget_s=10.0,
                budget=FIRST.episodes.budget,
            ),
            "references": (),
        }
    )


SHORT: Final = _short()


def _values(scores: EpisodeScores) -> dict[str, MeasureScored]:
    return {s.name: s for s in scores.measures if s.of is None}


def test_on_a_benchmark_each_context_has_its_goals_and_each_score_names_it(
    tmp_path: Path,
) -> None:
    Keeps.given.clear()
    experiment = _experiment(
        SHORT,
        conditions=[{}],
        policies=[{"factory": f"{__name__}:Keeps"}, {"factory": f"{__name__}:Warms"}],
    )
    out = tmp_path / "results"
    with Simulator(authorisation=AUTHORISATION) as simulator:
        records = run_experiment(
            simulator,
            json.dumps(experiment).encode(),
            out,
            said=lambda _: None,
            benchmarks=(SHORT,),
        )
        # Its context gave each policy the benchmark's goals, by day and by
        # night, and its record names them.
        assert Keeps.given == [SHORT.context_goals()]
        assert all(record.policy.goals == SHORT.context_goals() for record in records)
        # Every minute's readings: its context says so, its record names it,
        # and the front thermometer gave one a minute.
        assert Keeps.every[-1] == {60.0}
        assert all(record.policy.observations_every_s == 60.0 for record in records)
        taken = sorted(r.timestamp for r in Keeps.readings)
        assert len(taken) >= 9 * 60 - 2
        assert {(b - a).total_seconds() for a, b in pairwise(taken)} == {60.0}
        scores = [
            EpisodeScores.model_validate_json((out / SCORES / f"{n}.json").read_text())
            for n in range(2)
        ]
        assert all(s.benchmark == SHORT.named for s in scores)
        assert [m.name for m in scores[0].measures if m.of is None] == [
            m.measure.name
            for m in SHORT.measures
            if m.measure.name not in {"actions-by-status", "device-level-hours", "device-switches"}
        ]
        keeps, warms = (_values(s) for s in scores)
        # The heat given in the warm-up is left out of the measures.
        assert warms["heat-given"].value == 0.0
        # The constraints are comparable on a benchmark: numbers.
        for name in ("temperature-outside-band-by-night", "hours-humidity-above-limit"):
            assert isinstance(keeps[name].value, float)
        # The priced score weighs its measures at the benchmark's prices.
        priced = next(d for d in _definitions() if d.name == "priced-score")
        weighed = {d.named: keeps[d.name].value for d in _definitions() if d.name in keeps}
        assert keeps["priced-score"].value == priced_value(priced, weighed, SHORT.price_values())
        # Scored again from their records, on the benchmark the directory's
        # experiment names, given as the run was given it: the same scores,
        # and each replays to its digest. Without it, refused, naming it.
        with pytest.raises(ValueError, match="there is no benchmark 'climate-box-test'"):
            score_experiment(simulator, out, said=lambda _: None)
        assert score_experiment(simulator, out, said=lambda _: None, benchmarks=(SHORT,)) == ()
        again = [(out / SCORES / f"{n}.json").read_text() for n in range(2)]
        assert [EpisodeScores.model_validate_json(text) for text in again] == scores
        record = EpisodeRecord.model_validate_json((out / EPISODES / "0.json").read_text())
        assert check_record(simulator, record).same


def _definitions() -> list[Any]:
    from greenhouse_protocol.benchmark import packaged_measure

    return [packaged_measure(m.measure.name, m.measure.version) for m in SHORT.measures]


def test_a_night_measure_counts_the_nights_hours_after_the_warm_up() -> None:
    """Under a constant 8 °C outside, the climate box's unheated air is
    below the night's band all night: its hours outside, after the hour's
    warm-up, are the night's six, 1 h to 7 h; by day, 7 h to 9 h, two."""
    experiment = _experiment(SHORT, conditions=[{}])
    with Simulator(authorisation=AUTHORISATION) as simulator:
        from greenhouse_sim.experiment import carry_out_episode
        from greenhouse_sim.experiment.paired import Experiment

        ((place, episode),) = Experiment.model_validate(experiment).episodes(SHORT)
        carried = carry_out_episode(simulator, episode, place=place)
        values = _values(score_episode(simulator, carried.record, carried.run, benchmark=SHORT))
    assert values["hours-temperature-outside-band-by-night"].value == pytest.approx(6.0)
    assert values["hours-temperature-outside-band-by-day"].value == pytest.approx(2.0)


def test_a_policy_deciding_outside_its_benchmarks_cadence_is_refused(tmp_path: Path) -> None:
    experiment = _experiment(SHORT, conditions=[{}], policies=[{"factory": f"{__name__}:Hasty"}])
    with Simulator(authorisation=AUTHORISATION) as simulator, pytest.raises(ValueError) as refused:
        run_experiment(
            simulator, json.dumps(experiment).encode(), tmp_path / "out", benchmarks=(SHORT,)
        )
    assert "decides every 30 s: its benchmark's policies decide every 600 to 3600 s" in str(
        refused.value
    )


def test_a_benchmark_given_is_refused_as_a_packaged_one_is_before_any_episode(
    tmp_path: Path,
) -> None:
    """A benchmark given whose priced score weighs at a price it does not
    state is no benchmark: refused, naming why, and nothing is run."""
    priceless = SHORT.model_copy(
        update={"prices": tuple(p for p in SHORT.prices if p.price_id != "humidity-penalty")}
    )
    experiment = _experiment(priceless, conditions=[{}])
    with Simulator(authorisation=AUTHORISATION) as simulator, pytest.raises(ValueError) as refused:
        run_experiment(
            simulator, json.dumps(experiment).encode(), tmp_path / "out", benchmarks=(priceless,)
        )
    assert "is not a benchmark's file: 'priced-score' weighs at price 'humidity-penalty'" in str(
        refused.value
    )
    assert not (tmp_path / "out").exists()


def test_the_commands_take_a_benchmarks_file(tmp_path: Path) -> None:
    """`run` and `score` read the file of a benchmark that is not packaged."""
    from greenhouse_sim.experiment.__main__ import main

    benchmark = tmp_path / "benchmark.json"
    benchmark.write_text(SHORT.model_dump_json())
    experiment = tmp_path / "experiment.json"
    experiment.write_text(
        json.dumps(_experiment(SHORT, conditions=[{}], end_s=SHORT.episodes.end_s))
    )
    authorisation = tmp_path / "authorisation.json"
    authorisation.write_text(AUTHORISATION.model_dump_json())
    authorised = ["--authorisation", str(authorisation)]
    given = ["--benchmark", str(benchmark)]
    out = tmp_path / "results"
    assert main([*authorised, "run", str(experiment), "--out", str(out), *given]) == 0
    assert main([*authorised, "score", str(out), *given]) == 0
    assert main([*authorised, "score", str(out)]) == 1
