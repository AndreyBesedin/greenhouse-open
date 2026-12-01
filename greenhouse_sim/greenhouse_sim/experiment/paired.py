"""An experiment of paired episodes (P23.3): policies compared on the same
conditions, each episode leaving its record.

An experiment is a JSON file (`Experiment`, `experiment.schema.json`): its
id, its scenario and layout, its principal and its episodes' end, its
conditions, and its policies' entries, each with the seeds of its trials.
The runner runs every policy, at each of its seeds, on every condition, in
the file's order: for each condition, each policy, each seed. Each episode
is numbered from 0 in that order and runs on a run of its own. It writes
into a directory of its own, its names those of
`evaluation.experiment_directory`:

- `experiment.json`, the file as given, and `experiment.sha256`, its digest
  as `sha256sum` writes it;
- `episodes/N.json`, each episode's record, its place filled;
- `deliveries/N.jsonl`, for each episode the file asks to keep them, what
  each decision was given, a `Delivery` a line, which the record's trace
  counts and digests;
- `scores/N.json`, each episode's scores (P25.3, decisions 0081 and 0082),
  worked out by the evaluator once its policy has stopped, from its record
  and the run it carried out (`evaluation.scoring`): beside its record,
  never in its digest.

Its episodes run one after another on the simulator the runner is given, or
up to `jobs` at once, each in a process of its own, spawned, on a simulator
made there afresh with the given one's authorisation, crew and limits. A
simulator that holds what one made afresh would not know, a run store or a
scenario registered with it, is refused more than one job, before anything
is written. The episodes start in the file's order and end in any, each
written as it ends. An episode runs on a run of its own, and its record and
scores depend only on what it names: they are the same, byte for byte, on
one job or many, but for its decisions' times on the runner's timer
(`took_s`) and the measures made of them. An episode that fails stops the
experiment: no other starts, those running end and are written, and its
error is raised; on more than one job as `EpisodeFailed`, which names the
episode and whose cause is its worker's traceback.

An experiment may name the benchmark it runs (P25.4, decision 0081), by
name, version and digest, a packaged one (`greenhouse_sim.benchmarks`) or
one given, and the reference of the benchmark's it runs as, if any. The
runner then refuses it, naming each departure, unless it is the benchmark's
own: its scenario, layout and models, the reference's where it states its
own; some of the benchmark's tuning conditions, or all its held-out ones, in
its order; its episodes' end, compute budget and information budget, the
reference's where it states its own; its principal; and that principal's
grants, as the simulator authorises them. Each policy's context gives the
benchmark's goals, and its cadence is held to the benchmark's bounds. Its
episodes are scored on the benchmark (`evaluation.scoring`), and their
scores name it.

A record is checked by running its episode again from what it names, its
policy made again from its entry, and comparing the digests
(`check_record`): the test of a deterministic replay decision 0061 asks of
a given policy, not a promise of every one. A record is scored later the
same way (`score_record`): its episode run again, and scored on the run it
carries out again only if its digest is the record's, so that a new
version of a measure scores records already written; `score_experiment`
scores a directory's records so. Who may do what on the runs is the
simulator's (decision 0052), given to `run`, `check` and `score` alike.
"""

import hashlib
import multiprocessing
from collections.abc import Callable, Iterator, Sequence
from concurrent.futures import FIRST_COMPLETED, Future, ProcessPoolExecutor, wait
from dataclasses import dataclass
from pathlib import Path
from typing import Annotated, Self, TextIO

from greenhouse_protocol import experiment as records
from greenhouse_protocol.actions import Identifier
from greenhouse_protocol.authorisation import AuthorisationConfig
from greenhouse_protocol.benchmark import (
    Benchmark,
    BenchmarkNamed,
    BenchmarkScenario,
    EpisodeScores,
)
from greenhouse_protocol.budget import OBSERVATIONS_ONLY, InformationBudget
from greenhouse_protocol.contracts.policy import Delivery
from greenhouse_protocol.plan import Principal
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    NonNegativeInt,
    PositiveFloat,
    ValidationError,
    model_validator,
)

from greenhouse_sim.benchmarks import benchmark_named
from greenhouse_sim.domain.parts import Part

# The directory's names, still given here as they were before they moved.
from greenhouse_sim.evaluation.experiment_directory import (
    DELIVERIES as DELIVERIES,
)
from greenhouse_sim.evaluation.experiment_directory import (
    DIGEST_FILE as DIGEST_FILE,
)
from greenhouse_sim.evaluation.experiment_directory import (
    EPISODES as EPISODES,
)
from greenhouse_sim.evaluation.experiment_directory import (
    EXPERIMENT_FILE as EXPERIMENT_FILE,
)
from greenhouse_sim.evaluation.experiment_directory import (
    SCORES as SCORES,
)
from greenhouse_sim.evaluation.scoring import score_episode
from greenhouse_sim.experiment import (
    PLAN_ID,
    Episode,
    EpisodeCarriedOut,
    PolicyEntry,
    carry_out_episode,
    made_from,
)
from greenhouse_sim.json_schemas import JSON_SCHEMA_DIALECT
from greenhouse_sim.scenarios.layout_files import DEFAULT_LAYOUT
from greenhouse_sim.services.errors import NotFound, ServiceError
from greenhouse_sim.services.gateway import Crew
from greenhouse_sim.services.limits import Limits
from greenhouse_sim.services.playback import CONSUMER_CADENCE_S
from greenhouse_sim.services.runs import started_duration_s, started_weather
from greenhouse_sim.services.scenario_files import file_digest
from greenhouse_sim.services.scenarios import run_manifest, scenario
from greenhouse_sim.services.simulator import Simulator


class ExperimentPolicy(BaseModel):
    """A policy's entry in an experiment: as a `PolicyEntry`, with the seeds
    of its trials, each an episode on every condition; none, one trial at
    no seed, for a policy that does not draw."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    factory: str
    settings: dict[str, JsonValue] = Field(default_factory=dict)
    files: tuple[str, ...] = ()
    seeds: Annotated[tuple[NonNegativeInt, ...], Field(max_length=1000)] = ()

    def entries(self) -> list[PolicyEntry]:
        """Its entry at each of its seeds, in order."""
        fields = self.model_dump(exclude={"seeds"})
        return [PolicyEntry(**fields, seed=seed) for seed in self.seeds or (None,)]

    @model_validator(mode="after")
    def _its_entries_are_entries(self) -> Self:
        if len(set(self.seeds)) != len(self.seeds):
            raise ValueError("a policy's trials are at seeds each its own")
        self.entries()
        return self


class Experiment(BaseModel):
    """An experiment, as its file holds it: see the module. `keep_deliveries`
    names, by number, the episodes whose deliveries are kept."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    experiment_id: Identifier
    scenario_id: Annotated[str, Field(min_length=1)]
    layout: str | None = None
    principal: Principal
    end_s: PositiveFloat
    conditions: Annotated[tuple[records.Condition, ...], Field(min_length=1)]
    policies: Annotated[tuple[ExperimentPolicy, ...], Field(min_length=1)]
    plan_id: Identifier = PLAN_ID
    compute_budget_s: PositiveFloat | None = None
    budget: InformationBudget = OBSERVATIONS_ONLY
    keep_deliveries: tuple[NonNegativeInt, ...] = ()
    # The benchmark it runs, and the reference of the benchmark's it runs
    # as, if any: none on no benchmark.
    benchmark: BenchmarkNamed | None = None
    reference: Identifier | None = None

    def episodes(
        self, benchmark: Benchmark | None = None
    ) -> Iterator[tuple[records.EpisodePlace, Episode]]:
        """Each episode, with its place, in the file's order: on `benchmark`,
        its policy's context given the benchmark's goals, and its cadence
        held to the benchmark's bounds."""
        for at, condition in enumerate(self.conditions):
            for which, policy in enumerate(self.policies):
                for entry in policy.entries():
                    place = records.EpisodePlace(
                        experiment_id=self.experiment_id, condition=at, policy=which
                    )
                    yield place, self._episode(entry, condition, benchmark)

    def _episode(
        self, entry: PolicyEntry, condition: records.Condition, benchmark: Benchmark | None
    ) -> Episode:
        return Episode(
            scenario_id=self.scenario_id,
            policy=entry,
            principal=self.principal,
            end_s=self.end_s,
            layout=self.layout,
            condition=condition,
            plan_id=self.plan_id,
            compute_budget_s=self.compute_budget_s,
            budget=self.budget,
            goals=() if benchmark is None else benchmark.context_goals(),
            cadence=None if benchmark is None else benchmark.episodes.cadence,
            observations_every_s=(
                CONSUMER_CADENCE_S if benchmark is None else benchmark.episodes.observations_every_s
            ),
        )

    @model_validator(mode="after")
    def _a_reference_of_a_benchmark(self) -> Self:
        if self.reference is not None and self.benchmark is None:
            raise ValueError("an experiment runs as a reference of the benchmark it names")
        return self

    @model_validator(mode="after")
    def _kept_are_its_episodes(self) -> Self:
        count = len(self.conditions) * sum(len(p.entries()) for p in self.policies)
        beyond = [n for n in self.keep_deliveries if n >= count]
        if beyond:
            raise ValueError(f"an experiment of {count} episodes has no episode {beyond[0]}")
        return self


def experiment_json_schema() -> dict[str, JsonValue]:
    """The JSON Schema an experiment's file follows."""
    return {"$schema": JSON_SCHEMA_DIALECT, **Experiment.model_json_schema()}


def run_experiment(
    simulator: Simulator,
    given: bytes,
    out: Path,
    *,
    said: Callable[[str], None] = print,
    benchmarks: Sequence[Benchmark] = (),
    jobs: int = 1,
) -> list[records.EpisodeRecord]:
    """Runs the experiment `given`, a file's bytes, into `out`, a directory
    that does not exist or is empty: see the module. The benchmark it names
    is looked up among the packaged ones and `benchmarks`, and the
    experiment refused if it departs from it. Every condition is checked
    against the scenario before any episode runs. Up to `jobs` episodes run
    at once, refused for fewer than one, and for more than one on a
    simulator that holds what a worker's would not know. `said` is told of
    each episode as it ends, its scores written, and on more than one job
    of each that fails; the records are given in the file's order."""
    if jobs < 1:
        raise ValueError(f"an experiment runs its episodes on one job or more, not {jobs}")
    experiment = Experiment.model_validate_json(given)
    benchmark = experiment_benchmark(experiment, benchmarks)
    if benchmark is not None:
        departures = departures_from(simulator, experiment, benchmark)
        if departures:
            raise ValueError(
                f"the experiment departs from benchmark {benchmark.name!r} version"
                f" {benchmark.version}: {'; '.join(departures)}"
            )
    _check_conditions(simulator, experiment)
    again = _SimulatorAgain.of(simulator) if jobs > 1 else None
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"{out} holds files already: an experiment is written where none are")
    (out / EPISODES).mkdir(parents=True)
    (out / SCORES).mkdir()
    if experiment.keep_deliveries:
        (out / DELIVERIES).mkdir()
    (out / EXPERIMENT_FILE).write_bytes(given)
    digest = hashlib.sha256(given).hexdigest()
    (out / DIGEST_FILE).write_text(f"{digest}  {EXPERIMENT_FILE}\n")
    episodes = [
        _Numbered(number, place, episode, keep=number in experiment.keep_deliveries)
        for number, (place, episode) in enumerate(experiment.episodes(benchmark))
    ]
    if again is not None:
        return _run_in_workers(again, out.absolute(), episodes, benchmark, jobs=jobs, said=said)
    written = []
    for numbered in episodes:
        record = _carried_out_into(simulator, out, numbered, benchmark)
        said(numbered.ended(record))
        written.append(record)
    return written


class EpisodeFailed(Exception):
    """An experiment's episode that failed in a worker's process: its
    number, and the episode and its error said. Raised by the runner, its
    cause is the worker's traceback, or why the worker's process ended."""

    def __init__(self, number: int, said: str) -> None:
        # Both its arguments, so that it is made again as it crosses from
        # the worker's process.
        super().__init__(number, said)
        self.number = number

    def __str__(self) -> str:
        return str(self.args[1])


@dataclass(frozen=True)
class _Numbered:
    """An experiment's episode: its number and place in the file's order,
    and whether its deliveries are kept."""

    number: int
    place: records.EpisodePlace
    episode: Episode
    keep: bool

    @property
    def named(self) -> str:
        policy = self.episode.policy
        seed = policy.seed if isinstance(policy, PolicyEntry) else None
        return (
            f"episode {self.number}: condition {self.place.condition}, "
            f"policy {self.place.policy}, seed {seed}"
        )

    def ended(self, record: records.EpisodeRecord) -> str:
        return f"{self.named}: digest {record.digest[:16]}"

    def failed(self, error: Exception) -> EpisodeFailed:
        """Its failure, from the error it ended with."""
        if isinstance(error, EpisodeFailed):
            return error
        failure = EpisodeFailed(
            self.number, f"{self.named}: failed: {type(error).__name__}: {refusal(error)}"
        )
        failure.__cause__ = error
        return failure


def _carried_out_into(
    simulator: Simulator, out: Path, numbered: _Numbered, benchmark: Benchmark | None
) -> records.EpisodeRecord:
    """Carries an experiment's episode out on `simulator`, and writes into
    `out` its deliveries as it runs, if they are kept, then its record, then
    its scores."""
    number, place, episode = numbered.number, numbered.place, numbered.episode
    if numbered.keep:
        with (out / DELIVERIES / f"{number}.jsonl").open("w") as kept:
            carried = carry_out_episode(
                simulator, episode, place=place, kept=lambda d: _keep(kept, d)
            )
    else:
        carried = carry_out_episode(simulator, episode, place=place)
    record = carried.record
    (out / EPISODES / f"{number}.json").write_text(record.model_dump_json(indent=2))
    # Its policy stopped: the evaluator reads the run it carried out.
    _write_scores(out, number, score_episode(simulator, record, carried.run, benchmark=benchmark))
    return record


@dataclass(frozen=True)
class _SimulatorAgain:
    """What a worker makes its simulator with: the authorisation, crew and
    limits of the one the runner was given."""

    authorisation: AuthorisationConfig
    crew: Crew
    limits: Limits

    @classmethod
    def of(cls, simulator: Simulator) -> Self:
        """`simulator`'s, refused, saying why, if it holds what a simulator
        made afresh would not know."""
        held = []
        if simulator.runs is not None:
            held.append("a run store")
        if not simulator.catalogue.packaged_alone():
            held.append("scenarios registered with it, or configured otherwise")
        if held:
            raise ValueError(
                "an experiment on more than one job runs each episode in a process of its own,"
                " on a simulator made there afresh with this one's authorisation, crew and"
                f" limits: this one holds {' and '.join(held)}, which that one would not"
                " know; run it on one job"
            )
        return cls(simulator.authorisation, simulator.crew, simulator.limits)

    def simulator(self) -> Simulator:
        return Simulator(authorisation=self.authorisation, crew=self.crew, limits=self.limits)


def _carried_out_in_worker(
    again: _SimulatorAgain, out: Path, numbered: _Numbered, benchmark: Benchmark | None
) -> records.EpisodeRecord:
    """An episode carried out and written in a worker's process, on a
    simulator of its own; what fails is raised as `EpisodeFailed`, which
    the runner's process can always read back, whatever the error."""
    try:
        with again.simulator() as simulator:
            return _carried_out_into(simulator, out, numbered, benchmark)
    except Exception as error:
        raise numbered.failed(error) from error


def _run_in_workers(
    again: _SimulatorAgain,
    out: Path,
    episodes: Sequence[_Numbered],
    benchmark: Benchmark | None,
    *,
    jobs: int,
    said: Callable[[str], None],
) -> list[records.EpisodeRecord]:
    """Runs `episodes` up to `jobs` at once, each in a worker's process of
    its own, spawned, since a simulator runs threads, which a fork would
    not carry over; started in the file's order, and said as they end. The
    first to fail stops them: no other starts, those running end and are
    written, and its failure is raised."""
    waiting = iter(episodes)
    running: dict[Future[records.EpisodeRecord], _Numbered] = {}
    written: dict[int, records.EpisodeRecord] = {}
    failure: EpisodeFailed | None = None
    with ProcessPoolExecutor(
        max_workers=min(jobs, len(episodes)),
        mp_context=multiprocessing.get_context("spawn"),
        # A process for each episode, which lets its memory go as it ends.
        max_tasks_per_child=1,
    ) as workers:

        def start_next() -> None:
            numbered = next(waiting, None)
            if numbered is not None:
                started = workers.submit(_carried_out_in_worker, again, out, numbered, benchmark)
                running[started] = numbered

        for _ in range(jobs):
            start_next()
        while running:
            ended, _ = wait(running, return_when=FIRST_COMPLETED)
            for future in sorted(ended, key=lambda done: running[done].number):
                numbered = running.pop(future)
                try:
                    record = future.result()
                except Exception as error:
                    failed = numbered.failed(error)
                    failure = failure or failed
                    said(f"{failed}; the experiment stops as the episodes running end")
                    continue
                written[numbered.number] = record
                said(numbered.ended(record))
            # Each episode that ended seen first, so that none starts after a
            # failure among them, whatever their order.
            if failure is None:
                for _ in ended:
                    start_next()
    if failure is not None:
        raise failure
    return [written[numbered.number] for numbered in episodes]


def experiment_benchmark(
    experiment: Experiment, benchmarks: Sequence[Benchmark] = ()
) -> Benchmark | None:
    """The benchmark an experiment names, among the packaged ones and
    `benchmarks`, refused if none is the one it names; none if it names
    none."""
    if experiment.benchmark is None:
        return None
    return benchmark_named(experiment.benchmark, benchmarks)


def departures_from(
    simulator: Simulator, experiment: Experiment, benchmark: Benchmark
) -> tuple[str, ...]:
    """How an experiment departs from the benchmark it names, each said:
    nothing when it is the benchmark's own (see the module). As a reference,
    it takes the reference's scenario, budget and compute budget where the
    reference states its own."""
    reference = None
    if experiment.reference is not None:
        reference = benchmark.reference(experiment.reference)
        if reference is None:
            return (f"the benchmark has no reference {experiment.reference!r}",)
    stated = benchmark.scenario
    budget = benchmark.episodes.budget
    compute_budget_s = benchmark.episodes.compute_budget_s
    if reference is not None:
        stated = reference.scenario or stated
        budget = reference.budget or budget
        compute_budget_s = reference.compute_budget_s or compute_budget_s
    departures = list(_scenario_departures(simulator, experiment, stated))
    held_out = benchmark.conditions.held_out
    tuning = set(benchmark.conditions.tuning)
    if experiment.conditions != held_out and not set(experiment.conditions) <= tuning:
        departures.append(
            "its conditions are neither some of the benchmark's tuning conditions nor all its"
            " held-out ones, in its order"
        )
    if experiment.end_s != benchmark.episodes.end_s:
        departures.append(
            f"its episodes end at {experiment.end_s:g} s, not {benchmark.episodes.end_s:g} s"
        )
    if experiment.compute_budget_s != compute_budget_s:
        given = experiment.compute_budget_s
        departures.append(
            f"its compute budget is {'none' if given is None else f'{given:g} s'},"
            f" not {compute_budget_s:g} s"
        )
    if experiment.budget != budget:
        departures.append(
            f"its information budget is {experiment.budget.budget_id!r}, not {budget.budget_id!r}"
            " as the benchmark states it"
        )
    if experiment.principal != benchmark.principal:
        departures.append(
            f"its principal is {experiment.principal.id!r}, not {benchmark.principal.id!r}"
        )
    elif set(simulator.authorisation.grants_of(experiment.principal)) != set(benchmark.grants):
        departures.append(
            f"its principal {experiment.principal.id!r} is granted other than the benchmark's"
            " grants"
        )
    return tuple(departures)


def _scenario_departures(
    simulator: Simulator, experiment: Experiment, stated: BenchmarkScenario
) -> Iterator[str]:
    """How an experiment's scenario departs from the one its benchmark, or
    its reference, states: its id, its layout, its models and its file."""
    if experiment.scenario_id != stated.scenario_id:
        yield f"its scenario is {experiment.scenario_id!r}, not {stated.scenario_id!r}"
        return
    if (experiment.layout or DEFAULT_LAYOUT) != stated.layout:
        yield f"its layout is {experiment.layout!r}, not {stated.layout!r}"
    catalogue = simulator.catalogue
    try:
        manifest = run_manifest(catalogue, experiment.scenario_id)
    except NotFound:
        yield f"there is no scenario {experiment.scenario_id!r}"
        return
    crop_set = manifest.parameter_set
    grown_with = None if crop_set is None else records.ParameterSetRan(**crop_set.model_dump())
    models = {
        str(part): records.ModelRan(
            part=part,
            model=ran.model,
            version=ran.version,
            parameter_set=grown_with if part == Part.CROP else None,
        )
        for part, ran in manifest.models.items()
    }
    named = {model.part: model for model in stated.models}
    for part in sorted(models.keys() | named.keys()):
        if models.get(part) != named.get(part):
            given, wanted = _model_said(models.get(part)), _model_said(named.get(part))
            yield f"its {part} is {given}, not {wanted}"
    digest = file_digest(catalogue, simulator.runs, experiment.scenario_id)
    if digest != stated.file_sha256:
        its_file, stated_file = digest or "packaged", stated.file_sha256 or "packaged"
        yield f"its scenario's file is {its_file}, not {stated_file}"


def _model_said(model: records.ModelRan | None) -> str:
    if model is None:
        return "none"
    said = f"{model.model} version {model.version}"
    if model.parameter_set is not None:
        said += f" under {model.parameter_set.name} version {model.parameter_set.version}"
    return said


def _keep(file: TextIO, delivered: Delivery) -> None:
    file.write(delivered.model_dump_json() + "\n")


def _write_scores(out: Path, number: int, scores: EpisodeScores) -> None:
    (out / SCORES / f"{number}.json").write_text(scores.model_dump_json(indent=2))


def _check_conditions(simulator: Simulator, experiment: Experiment) -> None:
    """Each condition is one a run can be started on (decision 0075), and
    long enough for the experiment's end."""
    config = scenario(simulator.catalogue, experiment.scenario_id)
    for at, condition in enumerate(experiment.conditions):
        started_weather(condition.weather)
        if started_duration_s(config, condition.duration_days) < experiment.end_s:
            raise ValueError(f"condition {at} ends before the experiment's end")


class Checked(BaseModel):
    """A record checked: the digest it names, the one its episode gave
    again, and whether they agree."""

    model_config = ConfigDict(frozen=True)

    recorded: str
    again: str

    @property
    def same(self) -> bool:
        return self.recorded == self.again


def check_record(simulator: Simulator, record: records.EpisodeRecord) -> Checked:
    """Runs a record's episode again from what it names and gives both
    digests. Refused if its policy was not made from an entry, or a file
    its entry names is not the one it ran with."""
    return Checked(recorded=record.digest, again=_again(simulator, record).record.digest)


def score_record(
    simulator: Simulator, record: records.EpisodeRecord, benchmark: Benchmark | None = None
) -> EpisodeScores:
    """A record's scores, as the runner writes them beside it: its episode
    run again, as `check_record` runs it, and scored on `benchmark`, if any,
    from the record as it was written and the run it carries out again, if
    its digest is the record's. Refused, saying why, when it is another, and
    as `check_record` refuses a record."""
    again = _again(simulator, record)
    if again.record.digest != record.digest:
        raise ValueError(
            f"it replays to another digest: the record's {record.digest},"
            f" again {again.record.digest}"
        )
    return score_episode(simulator, record, again.run, benchmark=benchmark)


def score_experiment(
    simulator: Simulator,
    out: Path,
    *,
    said: Callable[[str], None] = print,
    benchmarks: Sequence[Benchmark] = (),
) -> tuple[int, ...]:
    """Scores again each record of an experiment's directory `out`, in the
    order of their numbers (`score_record`), and writes the scores of each
    that replays to its digest into `scores/N.json`, in place of those
    there; `said` is told of each. Gives the numbers of the records not
    scored: one that cannot be read as a record, that replays to another
    digest, or that `check_record` refuses, each said with why. The scores
    already beside a record not scored are left as they are. Each is scored
    on the benchmark the directory's experiment names, if it names one,
    looked up among the packaged ones and `benchmarks`, as the run looked it
    up. Refused for a directory that holds no record."""
    numbered = sorted(
        (int(path.stem), path) for path in (out / EPISODES).glob("*.json") if path.stem.isdecimal()
    )
    if not numbered:
        raise ValueError(f"{out} holds no episode's record to score")
    benchmark = experiment_benchmark(
        Experiment.model_validate_json((out / EXPERIMENT_FILE).read_bytes()), benchmarks
    )
    (out / SCORES).mkdir(exist_ok=True)
    not_scored = []
    for number, path in numbered:
        try:
            record = records.EpisodeRecord.model_validate_json(path.read_bytes())
            scores = score_record(simulator, record, benchmark)
        except (OSError, ValueError, ServiceError) as error:
            said(f"episode {number}: not scored: {refusal(error)}")
            not_scored.append(number)
            continue
        _write_scores(out, number, scores)
        said(f"episode {number}: scored, the same digest {record.digest[:16]}")
    return tuple(not_scored)


def refusal(error: Exception) -> str:
    """Why a command, or a record, was refused: each field a record's
    validation refused, by its place in the record, or the error's
    message."""
    if isinstance(error, ValidationError):
        return "; ".join(f"{'.'.join(map(str, e['loc']))}: {e['msg']}" for e in error.errors())
    if isinstance(error, ServiceError):
        return error.message
    return str(error)


def _again(simulator: Simulator, record: records.EpisodeRecord) -> EpisodeCarriedOut:
    """A record's episode run again from what it names, with the run it
    carries out. Refused as `check_record` refuses a record."""
    made = record.policy.made
    if made is None:
        raise ValueError("its policy was given made already: there is no entry to make it again")
    entry = PolicyEntry(**made.entry.model_dump())
    if made_from(entry).files != made.files:
        raise ValueError("a file its policy names is not the one it ran with")
    run = record.run
    episode = Episode(
        scenario_id=run.scenario_id,
        policy=entry,
        principal=record.policy.principal,
        end_s=run.episode_end_s,
        layout=run.layout,
        condition=run.condition,
        plan_id=record.policy.plan_id,
        compute_budget_s=record.policy.compute_budget_s,
        budget=record.policy.budget,
        goals=record.policy.goals,
        observations_every_s=record.policy.observations_every_s,
    )
    return carry_out_episode(simulator, episode, place=record.place)
