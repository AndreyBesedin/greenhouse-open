"""The first benchmark's privileged reference (P25.7, decision 0081): the
house's own controller, its loops reading the true air, run on the
benchmark's reference scenario by a policy that keeps everything; its
provenance naming its scenario's loops; and an experiment as the
benchmark's `controller-loops` reference, scored on the benchmark."""

import json
from pathlib import Path
from typing import Any, Final

from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup
from greenhouse_protocol.benchmark import (
    Benchmark,
    BenchmarkEpisodes,
    EpisodeScores,
    Information,
)
from greenhouse_protocol.contracts.policy import Keep

from greenhouse_sim.baselines import provenance
from greenhouse_sim.baselines.controller_loops import ControllerLoops
from greenhouse_sim.benchmarks import packaged_benchmark
from greenhouse_sim.evaluation.instruments import SetBy, equipment_states
from greenhouse_sim.experiment import Episode, carry_out_episode
from greenhouse_sim.experiment.paired import SCORES, Experiment, departures_from, run_experiment
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.units import HOUR_S

FIRST: Final = packaged_benchmark("climate-spring", 1)
LOOPS: Final = "benchmark_greenhouse_loops"
FACTORY: Final = "greenhouse_sim.baselines.controller_loops:ControllerLoops"
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="policies", principals=frozenset({FIRST.principal}), grants=FIRST.grants
        ),
    ),
)
MANIFEST: Final = (
    Path(__file__).parents[1] / "greenhouse_sim" / "scenarios" / "manifests" / f"{LOOPS}.json"
)


def test_the_loops_run_the_house_and_the_policy_gives_nothing() -> None:
    """Three hours of a spring night: the heating loop switches the heater
    on the house's true air, and no command does, as the policy gives no
    plan."""
    episode = Episode(
        scenario_id=LOOPS,
        policy=ControllerLoops({}, None),
        principal=FIRST.principal,
        end_s=3 * HOUR_S,
    )
    with Simulator(authorisation=AUTHORISATION) as simulator:
        carried = carry_out_episode(simulator, episode)
        states = equipment_states(simulator, carried.run, episode.end_s)
    assert all(isinstance(traced.decision, Keep) for traced in carried.record.trace)
    assert carried.record.outcomes == ()
    heater = states["heater"]
    assert any(state.set_by == SetBy.LOOP for state in heater[1:])
    assert all(state.set_by != SetBy.COMMAND for devices in states.values() for state in devices)


def test_its_provenance_names_its_scenarios_loops_and_its_label() -> None:
    described = provenance("controller_loops")
    assert described.information == Information.PRIVILEGED
    loops = FIRST.reference("controller-loops")
    assert loops is not None and loops.information == Information.PRIVILEGED
    controller = json.loads(MANIFEST.read_text())["models"]["controller"]["parameters"]
    stages = controller["venting"]["stages"]
    expected = {
        "day_from_s": controller["day_from_s"],
        "night_from_s": controller["night_from_s"],
        "heating_day_c": controller["heating"]["day_c"],
        "heating_night_c": controller["heating"]["night_c"],
        "heating_band_c": controller["heating"]["band_c"],
        "venting_day_c": controller["venting"]["day_c"],
        "venting_night_c": controller["venting"]["night_c"],
        "venting_band_c": controller["venting"]["band_c"],
        "first_stage_above_c": stages[0]["above_c"],
        "first_stage_level": stages[0]["level"],
        "second_stage_above_c": stages[1]["above_c"],
        "second_stage_level": stages[1]["level"],
        "decide_every_s": ControllerLoops.decide_every_s,
    }
    assert {p.name: p.value for p in described.parameters} == expected


def _experiment(on: Benchmark, conditions: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "experiment_id": "controller_loops",
        "scenario_id": LOOPS,
        "principal": on.principal.model_dump(mode="json"),
        "end_s": on.episodes.end_s,
        "conditions": conditions,
        "policies": [{"factory": FACTORY}],
        "compute_budget_s": on.episodes.compute_budget_s,
        "budget": on.episodes.budget.model_dump(mode="json"),
        "benchmark": on.named.model_dump(mode="json"),
        "reference": "controller-loops",
    }


def test_it_runs_as_the_benchmarks_reference_on_every_held_out_condition() -> None:
    held_out = [condition.model_dump(mode="json") for condition in FIRST.conditions.held_out]
    experiment = Experiment.model_validate(_experiment(FIRST, held_out))
    with Simulator(authorisation=AUTHORISATION) as simulator:
        assert departures_from(simulator, experiment, FIRST) == ()


def test_its_episodes_are_scored_on_the_benchmark(tmp_path: Path) -> None:
    """The first benchmark cut to three hours, the first its warm-up: an
    episode of the reference on a tuning condition, scored on it."""
    short = FIRST.model_copy(
        update={
            "name": "climate-spring-short",
            "episodes": BenchmarkEpisodes(
                end_s=3 * HOUR_S,
                warm_up_s=HOUR_S,
                observations_every_s=FIRST.episodes.observations_every_s,
                cadence=FIRST.episodes.cadence,
                compute_budget_s=FIRST.episodes.compute_budget_s,
                budget=FIRST.episodes.budget,
            ),
        }
    )
    tuning = [FIRST.conditions.tuning[0].model_dump(mode="json")]
    given = json.dumps(_experiment(short, tuning)).encode()
    with Simulator(authorisation=AUTHORISATION) as simulator:
        (record,) = run_experiment(
            simulator, given, tmp_path / "results", said=lambda _: None, benchmarks=(short,)
        )
    scores = EpisodeScores.model_validate_json(
        (tmp_path / "results" / SCORES / "0.json").read_text()
    )
    assert scores.benchmark == short.named
    assert record.policy.goals == short.context_goals()
    by_name = {s.name: s.value for s in scores.measures if s.of is None}
    assert isinstance(by_name["heat-given"], float) and by_name["heat-given"] > 0.0
    assert isinstance(by_name["priced-score"], float)
