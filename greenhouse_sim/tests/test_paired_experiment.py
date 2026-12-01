"""An experiment of paired episodes (P23.3): every policy at each of its
seeds on every condition, in the file's order, each episode's record written
with its place, deliveries kept on request, and a record checked by running
its episode again; its episodes run at once in workers' processes, their
records and scores those of one job, and the first to fail stopping them."""

import hashlib
import json
import re
import sys
from collections.abc import Iterator
from concurrent import futures
from pathlib import Path
from typing import Any, Final

import pytest
from greenhouse_protocol.actions import ActionKind
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup, Grant
from greenhouse_protocol.benchmark import FromRecord, RecordField, packaged_measures
from greenhouse_protocol.contracts.policy import Delivery
from greenhouse_protocol.experiment import EpisodeRecord, delivered, settings_sha256
from greenhouse_protocol.plan import Principal, PrincipalKind
from pydantic import ValidationError

from greenhouse_sim.experiment.__main__ import main
from greenhouse_sim.experiment.paired import (
    EpisodeFailed,
    Experiment,
    check_record,
    run_experiment,
)
from greenhouse_sim.scenarios import SCENARIO_REGISTRY
from greenhouse_sim.services.run_store import FolderStore
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.units import HOUR_S

# A worker's process starts from nothing and imports a policy's factory by
# its name.
sys.path.insert(0, str(Path(__file__).parent))

DOORS: Final = "experiment_support:Doors"
POLICY: Final = Principal(kind=PrincipalKind.POLICY, id="doors")
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="policies",
            principals=frozenset({POLICY}),
            grants=(Grant(kinds=frozenset({ActionKind.SET_LEVEL})),),
        ),
    ),
)
# Two policies on two conditions: the first at two seeds, the second at
# none, so six episodes, the second's deliveries kept.
EXPERIMENT: Final = {
    "experiment_id": "doors",
    "scenario_id": "airflow_box",
    "principal": POLICY.model_dump(mode="json"),
    "end_s": 3 * HOUR_S,
    "conditions": [{}, {"seed": 7, "weather": "cold_spring_day", "duration_days": 1}],
    "policies": [
        {"factory": DOORS, "settings": {"level": 0.5}, "seeds": [1, 2]},
        {"factory": DOORS, "settings": {"level": 0.25}},
    ],
    "keep_deliveries": [1],
}
# The measures made of the decisions' times on the runner's timer, which no
# two runs of an episode share.
TIMED: Final = frozenset(
    measure.name
    for measure in packaged_measures()
    if isinstance(measure.source, FromRecord) and measure.source.field == RecordField.DECISION_TIME
)


@pytest.fixture(scope="module")
def simulator() -> Iterator[Simulator]:
    with Simulator(authorisation=AUTHORISATION) as made:
        yield made


@pytest.fixture(scope="module")
def told_on_one_job() -> list[str]:
    """What the runner said of `results`' episodes."""
    return []


@pytest.fixture(scope="module")
def results(
    simulator: Simulator, tmp_path_factory: pytest.TempPathFactory, told_on_one_job: list[str]
) -> Path:
    out = tmp_path_factory.mktemp("results")
    run_experiment(simulator, json.dumps(EXPERIMENT).encode(), out, said=told_on_one_job.append)
    return out


def _record(results: Path, number: int) -> EpisodeRecord:
    return EpisodeRecord.model_validate_json((results / "episodes" / f"{number}.json").read_text())


def test_every_policy_at_each_seed_runs_on_every_condition_in_the_files_order(
    results: Path,
) -> None:
    given = (results / "experiment.json").read_bytes()
    assert json.loads(given) == EXPERIMENT
    assert (results / "experiment.sha256").read_text() == (
        f"{hashlib.sha256(given).hexdigest()}  experiment.json\n"
    )
    records = [_record(results, n) for n in range(6)]
    assert not (results / "episodes" / "6.json").exists()
    assert [
        (
            r.place and (r.place.condition, r.place.policy),
            r.policy.made and r.policy.made.entry.seed,
        )
        for r in records
    ] == [((0, 0), 1), ((0, 0), 2), ((0, 1), None), ((1, 0), 1), ((1, 0), 2), ((1, 1), None)]
    # Each condition's episodes share their run and its weather; the
    # conditions differ.
    for paired in (records[:3], records[3:]):
        assert len({(r.run.run_id, r.run.weather) for r in paired}) == 1
        assert len({r.digest for r in paired}) == 3
    assert records[0].run.run_id != records[3].run.run_id
    assert records[3].run.condition.weather == "cold_spring_day"


def test_the_deliveries_kept_are_those_the_record_counts_and_digests(results: Path) -> None:
    lines = (results / "deliveries" / "1.jsonl").read_text().splitlines()
    kept = [Delivery.model_validate_json(line) for line in lines]

    trace = _record(results, 1).trace
    assert len(kept) == len(trace) == 4
    for traced, delivery in zip(trace, kept, strict=True):
        assert traced.delivered.outcomes == delivered(delivery.outcomes)
        assert traced.delivered.observations == delivered(delivery.observations)
    assert sorted(path.name for path in (results / "deliveries").iterdir()) == ["1.jsonl"]


def test_a_record_checked_gives_its_digest_and_one_changed_does_not(
    simulator: Simulator, results: Path
) -> None:
    record = _record(results, 4)

    assert check_record(simulator, record).same
    assert record.policy.made is not None
    entry = record.policy.made.entry.model_copy(update={"settings": {"level": 0.75}})
    made = record.policy.made.model_copy(
        update={"entry": entry, "settings_sha256": settings_sha256(entry.settings)}
    )
    other = record.model_copy(update={"policy": record.policy.model_copy(update={"made": made})})
    checked = check_record(simulator, other)
    assert (checked.same, checked.recorded) == (False, record.digest)


def test_the_commands_run_an_experiment_and_check_its_records(
    results: Path, tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    granted = tmp_path / "authorisation.json"
    granted.write_text(AUTHORISATION.model_dump_json())
    record = results / "episodes" / "2.json"
    tampered = tmp_path / "2.json"
    written = json.loads(record.read_text())
    written["policy"]["made"]["entry"]["settings"]["level"] = 0.5
    tampered.write_text(json.dumps(written))
    experiment = tmp_path / "experiment.json"
    experiment.write_text(json.dumps({**EXPERIMENT, "conditions": [{}], "keep_deliveries": []}))

    run = ["--authorisation", str(granted), "run", str(experiment), "--out", str(tmp_path / "out")]

    assert main([*run, "--jobs", "0"]) == 1
    assert "refused: an experiment runs its episodes on one job or more" in capsys.readouterr().err
    # Its workers are given the grant: its doors open as on one job.
    assert main([*run, "--jobs", "2"]) == 0
    assert "episode 2: condition 0, policy 1, seed None" in capsys.readouterr().out
    assert _record(tmp_path / "out", 2).digest == _record(results, 2).digest
    assert main(["--authorisation", str(granted), "check", str(record)]) == 0
    assert "the same digest" in capsys.readouterr().out
    # A record whose settings were changed by hand is not one: it says why.
    assert main(["--authorisation", str(granted), "check", str(tampered)]) == 1
    assert "settings digest is not that of its settings" in capsys.readouterr().err
    # Without the grant its run was given, its doors are not opened again.
    assert main(["check", str(record)]) == 1
    assert "another digest" in capsys.readouterr().out


@pytest.mark.parametrize(
    ("changed", "says"),
    [
        ({"keep_deliveries": [6]}, "has no episode 6"),
        ({"policies": [{"factory": DOORS, "seeds": [1, 1]}]}, "each its own"),
        ({"conditions": []}, "at least 1"),
    ],
)
def test_an_experiment_that_cannot_be_run_is_refused(changed: dict[str, object], says: str) -> None:
    with pytest.raises(ValidationError, match=says):
        Experiment.model_validate({**EXPERIMENT, **changed})


def test_nothing_is_written_for_a_condition_shorter_than_the_experiment(
    simulator: Simulator, tmp_path: Path
) -> None:
    short = {**EXPERIMENT, "end_s": 2 * 86_400.0}

    with pytest.raises(ValueError, match="condition 1 ends before the experiment's end"):
        run_experiment(simulator, json.dumps(short).encode(), tmp_path / "out")
    assert not (tmp_path / "out").exists()
    (tmp_path / "full").mkdir()
    (tmp_path / "full" / "kept").write_text("")
    with pytest.raises(ValueError, match="holds files already"):
        run_experiment(simulator, json.dumps(EXPERIMENT).encode(), tmp_path / "full")


def _untimed_record(path: Path) -> str:
    """A record's file, its decisions' times on the runner's timer struck out."""
    return re.sub(r'"took_s": [^,\n]+', '"took_s": null', path.read_text())


def _untimed_scores(path: Path) -> dict[str, Any]:
    """An episode's scores, those made of its decisions' times struck out."""
    scores: dict[str, Any] = json.loads(path.read_text())
    for scored in scores["measures"]:
        if scored["name"] in TIMED:
            scored["value"] = None
    return scores


def test_on_two_jobs_each_episode_is_written_as_on_one(
    simulator: Simulator, results: Path, told_on_one_job: list[str], tmp_path: Path
) -> None:
    told: list[str] = []
    out = tmp_path / "on_two"

    ran = run_experiment(
        simulator, (results / "experiment.json").read_bytes(), out, said=told.append, jobs=2
    )

    # Its records given in the file's order, each said as it ended.
    assert [record.digest for record in ran] == [_record(results, n).digest for n in range(6)]
    assert sorted(told) == sorted(told_on_one_job)
    assert TIMED == {"decision-time-median", "decision-time-largest"}
    for number in range(6):
        episode, scores = f"episodes/{number}.json", f"scores/{number}.json"
        assert _untimed_record(out / episode) == _untimed_record(results / episode)
        assert _untimed_scores(out / scores) == _untimed_scores(results / scores)
    for written in ("experiment.json", "experiment.sha256", "deliveries/1.jsonl"):
        assert (out / written).read_bytes() == (results / written).read_bytes()
    assert {path.relative_to(out) for path in out.rglob("*")} == {
        path.relative_to(results) for path in results.rglob("*")
    }


def test_an_episode_failing_in_its_worker_stops_the_experiment_naming_it(
    simulator: Simulator, tmp_path: Path
) -> None:
    # Episode 0's factory is nowhere. Episode 1, beside it, starts once the
    # runner has said so; 2 and 3 would follow, on the other condition.
    told_file = tmp_path / "told"
    failing = {
        **EXPERIMENT,
        "policies": [
            {"factory": "experiment_support:Nowhere"},
            {
                "factory": "experiment_support:DoorsOnceTold",
                "settings": {"level": 0.5, "told": str(told_file)},
            },
        ],
    }
    told: list[str] = []

    def said(line: str) -> None:
        told.append(line)
        told_file.touch()

    with pytest.raises(EpisodeFailed) as failed:
        run_experiment(simulator, json.dumps(failing).encode(), tmp_path / "out", said=said, jobs=2)

    assert failed.value.number == 0
    assert str(failed.value).startswith(
        "episode 0: condition 0, policy 0, seed None: failed: ValueError: there is no policy"
        " factory experiment_support:Nowhere"
    )
    # Its cause is the worker's traceback.
    assert "there is no policy factory" in str(failed.value.__cause__)
    assert [line.partition(":")[0] for line in told] == ["episode 0", "episode 1"]
    # The episode running ended and was written; no other started.
    for folder, written in (
        ("episodes", "1.json"),
        ("scores", "1.json"),
        ("deliveries", "1.jsonl"),
    ):
        assert [path.name for path in (tmp_path / "out" / folder).iterdir()] == [written]


def test_no_episode_starts_after_a_failure_among_those_that_ended_together(
    simulator: Simulator, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    """Episode 0 ends well and episode 1 fails, seen together, the runner
    made to wait for every episode running: none starts after them, though
    episode 0 is seen first."""
    together = {
        **EXPERIMENT,
        "policies": [
            {"factory": "experiment_support:Doors", "settings": {"level": 0.5}},
            {"factory": "experiment_support:Nowhere"},
        ],
    }

    def every_one(running: Any, return_when: str) -> Any:
        return futures.wait(running, return_when=futures.ALL_COMPLETED)

    monkeypatch.setattr("greenhouse_sim.experiment.paired.wait", every_one)
    with pytest.raises(EpisodeFailed) as failed:
        run_experiment(
            simulator, json.dumps(together).encode(), tmp_path / "out", said=print, jobs=2
        )

    assert failed.value.number == 1
    assert [path.name for path in (tmp_path / "out" / "episodes").iterdir()] == ["0.json"]


def test_more_than_one_job_is_refused_on_a_simulator_its_workers_would_not_make(
    tmp_path: Path,
) -> None:
    given = json.dumps(EXPERIMENT).encode()
    another_box = SCENARIO_REGISTRY["airflow_box"].model_copy(update={"greenhouse_id": "another"})

    with (
        Simulator(authorisation=AUTHORISATION, runs=FolderStore(tmp_path / "runs")) as stored,
        pytest.raises(ValueError, match="this one holds a run store, which that one would not"),
    ):
        run_experiment(stored, given, tmp_path / "out", jobs=2)
    with Simulator(authorisation=AUTHORISATION) as registered:
        registered.catalogue.register(another_box)
        with pytest.raises(ValueError, match="holds scenarios registered with it"):
            run_experiment(registered, given, tmp_path / "out", jobs=2)
    assert not (tmp_path / "out").exists()
