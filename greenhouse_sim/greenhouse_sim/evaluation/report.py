"""A benchmark's report (P25.10, decision 0081): what experiments run on a
benchmark show, from their directories as the runner writes them
(`experiment.paired`: `experiment.json`, `episodes/N.json`,
`scores/N.json`, named in `experiment_directory`), in Markdown for a
reader and in JSON (`BenchmarkReport`), both the same bytes for the same
directories and benchmark.

- **Its directories:** the matched experiment's, whose policies are
  compared, and any later matched experiment's on the same conditions,
  such as a policy's run after the others', its policies numbered after
  theirs in the order given; and one for each of the benchmark's
  references, run as an experiment of its own since it departs from the
  benchmark in its scenario or its budget. An experiment's file names its
  benchmark (`benchmark`) and the reference it is run for (`reference`); for a file
  written before experiments named them, the caller labels each
  reference's directory and gives the benchmark. They are refused when
  their conditions differ, when their scores, or their files, name another
  benchmark than the file's or different ones, and when a record, its
  scores or its run is not that of its place in its experiment.
- **Each measure the benchmark compares,** each policy's value on each
  condition, a stochastic policy's seeds averaged and their spread given;
  then, for each matched policy, its difference from the comparator's,
  condition by condition, their mean over the conditions, with an interval
  by a percentile bootstrap over them, its resamples and seed stated, and
  the number of conditions (`comparisons`).
- **Feasibility:** an episode meets a constraint when how far outside its
  bounds it went, integrated, is within the benchmark's tolerance for it.
  Each episode that does not is named; none is dropped.
- **The trade-off:** each policy's heat given against its hours with the
  air's temperature outside its band, by day and by night, the matched
  policies no other beats on both marked.
- **The priced ranking:** each policy's priced score worked out again from
  the measures it weighs (`measuring.priced_value`), at the benchmark's
  penalty prices and at half and double them, its heat's price as stated,
  ranked the least first at each, and each place that moves named.
- **What the benchmark reports alone,** such as the harvest: the crop
  model's prediction, shown and never compared or ranked.
- **The references,** privileged or oracles, shown beside the matched
  policies and never ranked with them, nor paired as the comparator.
- **What it was made from:** the benchmark's name, version and digest;
  what the scores were scored on; each experiment's file's digest; every
  record's digest; the software that ran and scored them; and the
  decisions' time on the runner's timer. The runner records no wall time
  for an experiment, so the report gives none.

A value that is not comparable is shown with its reason, and never
averaged: a mean, a difference or a rank over it is not comparable too.
"""

import hashlib
from collections.abc import Callable, Iterable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from functools import partial
from math import fsum
from pathlib import Path
from statistics import fmean
from typing import Annotated, Final, Literal

from greenhouse_protocol.actions import Identifier
from greenhouse_protocol.benchmark import (
    Aggregation,
    Benchmark,
    BenchmarkNamed,
    BenchmarkReference,
    EpisodeScores,
    FromInstrument,
    FromMeasures,
    Information,
    Instrument,
    MeasureClass,
    MeasureDefinition,
    MeasureNamed,
    MeasureRole,
    MeasureValue,
    NotComparable,
    Price,
    packaged_measures,
)
from greenhouse_protocol.contracts.policy import PolicyIdentity
from greenhouse_protocol.experiment import (
    Condition,
    EpisodePlace,
    EpisodeRecord,
    PolicyEntry,
    Software,
)
from greenhouse_protocol.measuring import priced_value
from pydantic import BaseModel, ConfigDict, Field, JsonValue, NonNegativeInt

from greenhouse_sim.evaluation.comparisons import (
    FEWEST_CONDITIONS,
    Bootstrap,
    pareto_front,
    ranks,
    seeds_spread,
)
from greenhouse_sim.evaluation.experiment_directory import EPISODES, EXPERIMENT_FILE, SCORES

# The report's format, changed when a reader of the last could misread it.
REPORT_VERSION: Final = 1
# The scales the penalty prices are ranked at: half, as stated, and double.
STATED: Final = 1.0
PENALTY_SCALES: Final = (0.5, STATED, 2.0)
# The house air's quantity whose hours outside its band the trade-off counts.
AIR_TEMPERATURE: Final = "temperature"


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)


class BootstrapStated(_Model):
    """The interval's bootstrap, as the report states it."""

    resamples: int
    seed: int
    confidence: float


class ExperimentReported(_Model):
    """An experiment the report reads: its id and its file's SHA-256, the
    reference it is run for, none for a matched experiment, what its
    policies are given, its episodes, the software that ran and scored
    them, and its decisions with their time on the runner's timer."""

    experiment_id: Identifier
    experiment_sha256: str
    reference: Identifier | None
    information: Information
    episodes: int
    ran_with: tuple[Software, ...]
    scored_with: tuple[Software, ...]
    decisions: int
    decisions_took_s: float


class PolicyReported(_Model):
    """A policy of an experiment: its label in the report (`P1` for the
    matched policies' second, numbered through the matched experiments in
    the order given; a reference's id for a reference's), its
    experiment and place in it, the reference it is, what it is given, its
    identity, its factory and settings' digest, and its seeds."""

    label: str
    experiment_id: Identifier
    policy: int
    reference: Identifier | None
    information: Information
    identity: PolicyIdentity
    factory: str
    settings_sha256: str
    seeds: tuple[int | None, ...]


class OnCondition(_Model):
    """A policy's value on one condition: each seed's, their mean, and their
    spread (none for one seed, or a value not comparable)."""

    condition: int
    seeds: tuple[MeasureValue, ...]
    mean: MeasureValue
    sd: float | None
    low: float | None
    high: float | None


class PolicyValues(_Model):
    """A policy's values of a measure on each condition, and their mean
    over the conditions."""

    policy: str
    by_condition: tuple[OnCondition, ...]
    mean: MeasureValue


class Difference(_Model):
    """A matched policy's value less the comparator's, on each condition;
    their mean, its interval (none for a mean not comparable, or over one
    condition), and the number of conditions."""

    policy: str
    by_condition: tuple[MeasureValue, ...]
    mean: MeasureValue
    interval: tuple[float, float] | None
    conditions: int


class MeasureReported(_Model):
    """A measure of the benchmark's, or one part of it (a device, a status),
    with each policy's values and, for a measure compared, each matched
    policy's differences from the comparator."""

    name: str
    version: int
    digest: str
    of: str | None
    unit: str
    measure_class: MeasureClass
    role: MeasureRole
    values: tuple[PolicyValues, ...]
    differences: tuple[Difference, ...]


class NotMet(_Model):
    """An episode that does not meet a constraint, by its experiment, its
    number, its condition and its seed, and how far outside its bounds it
    went."""

    experiment_id: Identifier
    episode: int
    condition: int
    seed: int | None
    value: float


class PolicyFeasibility(_Model):
    """A policy's episodes against one constraint: how many meet it, each
    that does not, and how many are not comparable."""

    policy: str
    met: int
    not_met: tuple[NotMet, ...]
    not_comparable: int


class ConstraintFeasibility(_Model):
    """A constraint of the benchmark's, the measure of how far outside it an
    episode goes, its tolerance in the measure's unit, and each policy's
    episodes against it."""

    goal: Identifier
    measure: MeasureNamed
    tolerance: float
    unit: str
    policies: tuple[PolicyFeasibility, ...]


class TradeOffPoint(_Model):
    """A policy's heat given and hours outside its band, each its mean over
    the conditions; whether no other matched policy beats it on both, none
    for a reference or a point not comparable."""

    policy: str
    heat: MeasureValue
    hours_outside: MeasureValue
    on_front: bool | None


class TradeOff(_Model):
    """The heat given against the hours outside the band: the measures it
    reads, and each policy's point; or why it is not drawn."""

    heat: MeasureNamed | None
    hours: tuple[MeasureNamed, ...]
    points: tuple[TradeOffPoint, ...]
    not_drawn: str | None


class PricedAt(_Model):
    """A policy's priced score, its mean over the conditions, with the
    penalty prices at a scale; and its rank, none for a reference or a
    score not comparable."""

    scale: float
    score: MeasureValue
    rank: int | None


class PolicyPriced(_Model):
    policy: str
    at: tuple[PricedAt, ...]


class RankMoved(_Model):
    """A matched policy whose rank at a scale of the penalty prices is not
    its rank at the stated prices."""

    scale: float
    policy: str
    stated: int
    rank: int


class PricedRanking(_Model):
    """A priced score worked out again from the measures it weighs at the
    benchmark's prices, its penalties at each scale: the prices, those
    scaled, each policy's score and rank, and each rank that moves."""

    measure: MeasureNamed
    unit: str
    prices: tuple[Price, ...]
    penalties: tuple[Identifier, ...]
    policies: tuple[PolicyPriced, ...]
    moved: tuple[RankMoved, ...]


class RecordReported(_Model):
    experiment_id: Identifier
    episode: int
    policy: str
    condition: int
    seed: int | None
    record_digest: str


class BenchmarkReport(_Model):
    """A benchmark's report: see the module."""

    report_version: Literal[1] = REPORT_VERSION
    benchmark: BenchmarkNamed
    # The benchmark the scores were scored on: none for scores on the
    # packaged measures, over the whole episode, with no goal or price.
    scored_on: BenchmarkNamed | None
    conditions: tuple[Condition, ...]
    held_out: bool
    comparator: str
    bootstrap: BootstrapStated
    references: tuple[BenchmarkReference, ...]
    experiments: tuple[ExperimentReported, ...]
    policies: tuple[PolicyReported, ...]
    measures: tuple[MeasureReported, ...]
    feasibility: tuple[ConstraintFeasibility, ...]
    trade_off: TradeOff
    priced: tuple[PricedRanking, ...]
    records: tuple[RecordReported, ...]


class _Read(BaseModel):
    """A part of an experiment's file the report reads; the rest, the
    runner's (`experiment.paired.Experiment`), it leaves."""

    model_config = ConfigDict(frozen=True, extra="ignore")


class FilePolicy(_Read):
    """A policy's entry in an experiment's file, with the seeds of its
    trials: none, one trial at no seed."""

    factory: str
    settings: dict[str, JsonValue] = Field(default_factory=dict)
    files: tuple[str, ...] = ()
    seeds: tuple[NonNegativeInt, ...] = ()

    def entries(self) -> list[PolicyEntry]:
        """Its entry at each of its seeds, in order."""
        return [
            PolicyEntry(factory=self.factory, settings=self.settings, files=self.files, seed=seed)
            for seed in self.seeds or (None,)
        ]


class ExperimentFile(_Read):
    """An experiment's file, as the report reads it: its id, conditions and
    policies, the benchmark it names, and the reference of the benchmark's
    it runs as, each none in a file written before experiments named them."""

    experiment_id: Identifier
    conditions: Annotated[tuple[Condition, ...], Field(min_length=1)]
    policies: Annotated[tuple[FilePolicy, ...], Field(min_length=1)]
    benchmark: BenchmarkNamed | None = None
    reference: Identifier | None = None

    def places(self) -> Iterator[tuple[EpisodePlace, PolicyEntry]]:
        """Each episode's place and entry, in the order its runner numbers
        them: for each condition, each policy, each seed."""
        for at in range(len(self.conditions)):
            for which, policy in enumerate(self.policies):
                for entry in policy.entries():
                    place = EpisodePlace(
                        experiment_id=self.experiment_id, condition=at, policy=which
                    )
                    yield place, entry


@dataclass(frozen=True)
class _Episode:
    number: int
    condition: int
    policy: int
    seed: int | None
    record: EpisodeRecord
    scores: EpisodeScores


@dataclass(frozen=True)
class _Directory:
    """An experiment's directory read, and the benchmark's reference it is
    run for: none for a matched experiment's."""

    experiment: ExperimentFile
    sha256: str
    episodes: tuple[_Episode, ...]
    reference: BenchmarkReference | None = None

    @property
    def experiment_id(self) -> str:
        return self.experiment.experiment_id

    @property
    def information(self) -> Information:
        return Information.MATCHED if self.reference is None else self.reference.information


@dataclass(frozen=True)
class _Policy:
    reported: PolicyReported
    # Its episodes on each condition, in its seeds' order.
    by_condition: tuple[tuple[_Episode, ...], ...]

    @property
    def label(self) -> str:
        return self.reported.label

    @property
    def matched(self) -> bool:
        return self.reported.reference is None


def read_directory(path: Path) -> _Directory:
    """An experiment's directory: its file, and each episode's record and
    scores, in the file's order. Refused when one is missing, when a record
    is not that of its place, its condition and policy entry the file's
    there, or its scores are not of its record."""
    given = (path / EXPERIMENT_FILE).read_bytes()
    experiment = ExperimentFile.model_validate_json(given)
    episodes = []
    for number, (place, entry) in enumerate(experiment.places()):
        record = EpisodeRecord.model_validate_json(
            (path / EPISODES / f"{number}.json").read_bytes()
        )
        scores = EpisodeScores.model_validate_json((path / SCORES / f"{number}.json").read_bytes())
        made = record.policy.made
        condition = experiment.conditions[place.condition]
        if (
            record.place != place
            or record.run.condition != condition
            or made is None
            or made.entry != entry
        ):
            raise ValueError(f"{path}: episode {number}'s record is not that of its place")
        if scores.record_digest != record.digest:
            raise ValueError(f"{path}: episode {number}'s scores are another record's")
        episodes.append(
            _Episode(number, place.condition, place.policy, made.entry.seed, record, scores)
        )
    return _Directory(experiment, hashlib.sha256(given).hexdigest(), tuple(episodes))


def benchmark_report(
    benchmark: Benchmark,
    directories: Sequence[Path],
    *,
    comparator: int,
    references: Mapping[Path, str] | None = None,
    bootstrap: Bootstrap | None = None,
    definitions: Mapping[MeasureNamed, MeasureDefinition] | None = None,
) -> BenchmarkReport:
    """The report on `directories`, run on `benchmark`: see the module.
    `comparator` is the matched policy the others are paired against, by
    its place from 0 among the matched experiments' policies, numbered in
    the order the directories are given; `references` labels a directory whose
    file does not say it is a reference's, with the benchmark's reference
    id. The bootstrap is `comparisons.Bootstrap`'s unless given, and the
    measures' definitions the packaged ones. Refused, saying why, as the
    module says, and for a benchmark's file that is not one, for no matched
    experiment, and for a comparator it has not."""
    if definitions is None:
        definitions = {definition.named: definition for definition in packaged_measures()}
    if refusals := benchmark.refusals(definitions):
        raise ValueError(f"the benchmark's file is not one: {'; '.join(refusals)}")
    labelled = {path.resolve(): reference for path, reference in (references or {}).items()}
    if stray := sorted(set(labelled) - {path.resolve() for path in directories}):
        raise ValueError(f"a reference is labelled on a directory not read: {stray[0]}")
    read = [_with_reference(benchmark, path, labelled) for path in directories]
    matched = [d for d in read if d.reference is None]
    if not matched:
        raise ValueError("a report reads a matched experiment: every directory is a reference's")
    conditions = matched[0].experiment.conditions
    _check(benchmark, read, conditions)
    policies: list[_Policy] = []
    for d in read:
        # A matched experiment's policies are numbered after the earlier ones'.
        numbered = sum(policy.matched for policy in policies)
        policies.extend(_policies(d, first=numbered if d.reference is None else 0))
    if not 0 <= comparator < sum(policy.matched for policy in policies):
        raise ValueError(f"the matched experiments have no policy {comparator}")
    labels = [policy.label for policy in policies]
    if repeated := sorted({label for label in labels if labels.count(label) > 1}):
        raise ValueError(f"two policies are labelled {repeated[0]!r}: a reference takes its id")
    compared = next(policy for policy in policies if policy.label == f"P{comparator}")
    drawn = bootstrap or Bootstrap()
    measures = tuple(
        reported
        for named in benchmark.measures
        for reported in _measure(definitions[named.measure], named.role, policies, compared, drawn)
    )
    return BenchmarkReport(
        benchmark=benchmark.named,
        scored_on=next(iter(_scored_on(read))),
        conditions=conditions,
        held_out=_held_out(benchmark, conditions),
        comparator=compared.label,
        bootstrap=BootstrapStated(
            resamples=drawn.resamples, seed=drawn.seed, confidence=drawn.confidence
        ),
        references=tuple(d.reference for d in read if d.reference is not None),
        experiments=tuple(_experiment(d) for d in read),
        policies=tuple(policy.reported for policy in policies),
        measures=measures,
        feasibility=_feasibility(benchmark, definitions, policies),
        trade_off=_trade_off(_compared(benchmark, definitions), measures, policies),
        priced=_priced(benchmark, definitions, policies),
        records=tuple(_records(read, policies)),
    )


def _with_reference(benchmark: Benchmark, path: Path, labelled: Mapping[Path, str]) -> _Directory:
    """A directory read, with the reference its file names, or it is
    labelled with: refused when they differ, or the benchmark states none
    by that id."""
    read = read_directory(path)
    said, label = read.experiment.reference, labelled.get(path.resolve())
    if said is not None and label is not None and said != label:
        raise ValueError(f"{path} is reference {said!r}'s experiment, not {label!r}'s")
    reference_id = said if said is not None else label
    if reference_id is None:
        return read
    reference = benchmark.reference(reference_id)
    if reference is None:
        raise ValueError(f"the benchmark states no reference {reference_id!r}")
    return replace(read, reference=reference)


def _scored_on(read: Sequence[_Directory]) -> set[BenchmarkNamed | None]:
    return {episode.scores.benchmark for d in read for episode in d.episodes}


def _check(
    benchmark: Benchmark, read: Sequence[_Directory], conditions: Sequence[Condition]
) -> None:
    """One experiment for each reference, each its own id; all on the same
    conditions, each on its scenario, to the benchmark's end and with its
    information budget, a reference's own where it states one; their files
    and scores naming the benchmark, or none."""
    for kind, names in (
        ("reference", [d.reference.reference_id for d in read if d.reference is not None]),
        ("experiment id", [d.experiment_id for d in read]),
    ):
        if repeated := sorted({name for name in names if names.count(name) > 1}):
            raise ValueError(f"a report reads one experiment for each {kind}: {repeated[0]!r}")
    scored_on = _scored_on(read)
    if len(scored_on) > 1:
        raise ValueError("the experiments' scores name different benchmarks")
    if ({d.experiment.benchmark for d in read} | scored_on) - {None, benchmark.named}:
        raise ValueError(
            f"the experiments are named on another benchmark than {benchmark.name!r}"
            f" version {benchmark.version}, digest {benchmark.digest}"
        )
    for d in read:
        if d.experiment.conditions != tuple(conditions):
            raise ValueError(
                f"experiment {d.experiment_id!r}'s conditions are not the first matched"
                " experiment's"
            )
        scenario = benchmark.scenario
        if d.reference is not None and d.reference.scenario is not None:
            scenario = d.reference.scenario
        budget = benchmark.episodes.budget
        if d.reference is not None and d.reference.budget is not None:
            budget = d.reference.budget
        for episode in d.episodes:
            run = episode.record.run
            if (run.scenario_id, run.layout) != (scenario.scenario_id, scenario.layout):
                raise ValueError(
                    f"experiment {d.experiment_id!r} runs {run.scenario_id!r},"
                    f" layout {run.layout!r}: not the benchmark's {scenario.scenario_id!r},"
                    f" layout {scenario.layout!r}"
                )
            if run.episode_end_s != benchmark.episodes.end_s:
                raise ValueError(
                    f"experiment {d.experiment_id!r}'s episodes end at {run.episode_end_s} s,"
                    f" not the benchmark's {benchmark.episodes.end_s} s"
                )
            # A policy given more than its place's budget is no longer
            # matched, nor the reference it is said to be.
            given = episode.record.policy.budget
            if given != budget:
                raise ValueError(
                    f"experiment {d.experiment_id!r}'s episode {episode.number} is given"
                    f" information budget {given.budget_id!r}, not {budget.budget_id!r}"
                )


def _held_out(benchmark: Benchmark, conditions: Sequence[Condition]) -> bool:
    """Whether the conditions are the benchmark's held-out ones, not its
    tuning ones: refused for a condition it does not state, or both kinds."""
    tuning, held_out = benchmark.conditions.tuning, benchmark.conditions.held_out
    if any(condition not in (*tuning, *held_out) for condition in conditions):
        raise ValueError("the experiments run on a condition the benchmark does not state")
    if all(condition in held_out for condition in conditions):
        return True
    if all(condition in tuning for condition in conditions):
        return False
    raise ValueError("the experiments run on the benchmark's tuning and held-out conditions both")


def _policies(read: _Directory, *, first: int = 0) -> Iterator[_Policy]:
    """Each policy of an experiment, labelled `P1` for a matched
    experiment's policy 1 when `first` is 0, its first policy `P<first>`,
    and by its reference's id for a reference's, with its place when the
    reference's experiment has more than one."""
    policies = read.experiment.policies
    for at, policy in enumerate(policies):
        mine = [episode for episode in read.episodes if episode.policy == at]
        label = f"P{first + at}"
        if read.reference is not None:
            label = read.reference.reference_id + ("" if len(policies) == 1 else f"/{label}")
        made = mine[0].record.policy.made
        assert made is not None
        reported = PolicyReported(
            label=label,
            experiment_id=read.experiment_id,
            policy=at,
            reference=None if read.reference is None else read.reference.reference_id,
            information=read.information,
            identity=mine[0].record.policy.identity,
            factory=policy.factory,
            settings_sha256=made.settings_sha256,
            seeds=tuple(entry.seed for entry in policy.entries()),
        )
        yield _Policy(
            reported,
            tuple(
                tuple(episode for episode in mine if episode.condition == condition)
                for condition in range(len(read.experiment.conditions))
            ),
        )


def _value(episode: _Episode, *, named: MeasureNamed, of: str | None) -> MeasureValue:
    for scored in episode.scores.measures:
        if (scored.name, scored.version, scored.of) == (named.name, named.version, of):
            return scored.value
    part = "" if of is None else f" for {of!r}"
    return NotComparable(
        not_comparable=f"episode {episode.number} gives no value of {named.name!r}{part}"
    )


def _parts(definition: MeasureDefinition, policies: Sequence[_Policy]) -> list[str | None]:
    """The parts a measure is scored for, none for a whole one: refused when
    an episode gives it no value, or one by another definition."""
    parts: set[str | None] = set()
    for policy in policies:
        for episode in (e for episodes in policy.by_condition for e in episodes):
            mine = [
                scored
                for scored in episode.scores.measures
                if (scored.name, scored.version) == (definition.name, definition.version)
            ]
            where = f"experiment {policy.reported.experiment_id!r}'s episode {episode.number}"
            if not mine:
                raise ValueError(
                    f"{where} has no score of {definition.name!r} version {definition.version}"
                )
            if any(scored.digest != definition.digest for scored in mine):
                raise ValueError(
                    f"{where} is scored by another definition of {definition.name!r}"
                    f" version {definition.version}"
                )
            parts |= {scored.of for scored in mine}
    return sorted(parts, key=lambda of: (of is not None, of or ""))


def _not_comparable(values: Sequence[MeasureValue]) -> NotComparable:
    reasons = sorted({v.not_comparable for v in values if isinstance(v, NotComparable)})
    return NotComparable(not_comparable="; ".join(reasons))


def _numbers(values: Sequence[MeasureValue]) -> list[float] | None:
    """The values, if every one is a number."""
    numbers = [value for value in values if not isinstance(value, NotComparable)]
    return numbers if len(numbers) == len(values) else None


def _on_condition(condition: int, values: Sequence[MeasureValue]) -> OnCondition:
    numbers = _numbers(values)
    if numbers is None:
        return OnCondition(
            condition=condition,
            seeds=tuple(values),
            mean=_not_comparable(values),
            sd=None,
            low=None,
            high=None,
        )
    spread = seeds_spread(numbers)
    return OnCondition(
        condition=condition,
        seeds=tuple(values),
        mean=spread.mean,
        sd=spread.sd,
        low=spread.low,
        high=spread.high,
    )


def _over_conditions(by_condition: Sequence[MeasureValue]) -> MeasureValue:
    numbers = _numbers(by_condition)
    if numbers is not None:
        return fmean(numbers)
    on = [str(at) for at, value in enumerate(by_condition) if isinstance(value, NotComparable)]
    return NotComparable(not_comparable=f"not comparable on condition {', '.join(on)}")


def _values(policy: _Policy, episode_value: Callable[[_Episode], MeasureValue]) -> PolicyValues:
    """A policy's value on each condition, its seeds' averaged, and their
    mean over the conditions."""
    by_condition = tuple(
        _on_condition(at, [episode_value(episode) for episode in episodes])
        for at, episodes in enumerate(policy.by_condition)
    )
    return PolicyValues(
        policy=policy.label,
        by_condition=by_condition,
        mean=_over_conditions([on.mean for on in by_condition]),
    )


def _difference(mine: PolicyValues, theirs: PolicyValues, bootstrap: Bootstrap) -> Difference:
    """A policy's values less the comparator's, paired by condition."""
    by_condition: list[MeasureValue] = []
    for my, their in zip(mine.by_condition, theirs.by_condition, strict=True):
        if isinstance(my.mean, NotComparable) or isinstance(their.mean, NotComparable):
            by_condition.append(_not_comparable([my.mean, their.mean]))
        else:
            by_condition.append(my.mean - their.mean)
    differences = _numbers(by_condition)
    interval = (
        bootstrap.interval(differences)
        if differences is not None and len(differences) >= FEWEST_CONDITIONS
        else None
    )
    return Difference(
        policy=mine.policy,
        by_condition=tuple(by_condition),
        mean=_over_conditions(by_condition),
        interval=interval,
        conditions=len(by_condition),
    )


def _measure(
    definition: MeasureDefinition,
    role: MeasureRole,
    policies: Sequence[_Policy],
    comparator: _Policy,
    bootstrap: Bootstrap,
) -> Iterator[MeasureReported]:
    """A measure, or each of its parts, with each policy's values and, if
    it is compared, each matched policy's differences from the
    comparator's."""
    for of in _parts(definition, policies):
        values = {
            policy.label: _values(policy, partial(_value, named=definition.named, of=of))
            for policy in policies
        }
        differences = tuple(
            _difference(values[policy.label], values[comparator.label], bootstrap)
            for policy in policies
            if role == MeasureRole.COMPARED and policy.matched and policy is not comparator
        )
        yield MeasureReported(
            name=definition.name,
            version=definition.version,
            digest=definition.digest,
            of=of,
            unit=definition.unit,
            measure_class=definition.measure_class,
            role=role,
            values=tuple(values.values()),
            differences=differences,
        )


def _compared(
    benchmark: Benchmark, definitions: Mapping[MeasureNamed, MeasureDefinition]
) -> list[MeasureDefinition]:
    return [
        definitions[named.measure]
        for named in benchmark.measures
        if named.role == MeasureRole.COMPARED
    ]


def _feasibility(
    benchmark: Benchmark,
    definitions: Mapping[MeasureNamed, MeasureDefinition],
    policies: Sequence[_Policy],
) -> tuple[ConstraintFeasibility, ...]:
    """Each constraint, by each measure compared of how far outside its
    bounds an episode goes, against its tolerance."""
    return tuple(
        ConstraintFeasibility(
            goal=goal.goal.goal_id,
            measure=definition.named,
            tolerance=goal.tolerance,
            unit=definition.unit,
            policies=tuple(
                _policy_feasibility(policy, definition.named, goal.tolerance) for policy in policies
            ),
        )
        for goal in benchmark.goals
        if goal.tolerance is not None
        for definition in _compared(benchmark, definitions)
        if definition.aggregation == Aggregation.INTEGRAL_OUTSIDE
        and definition.goal == goal.goal.goal_id
    )


def _policy_feasibility(
    policy: _Policy, named: MeasureNamed, tolerance: float
) -> PolicyFeasibility:
    met, not_comparable, not_met = 0, 0, []
    for episode in (e for episodes in policy.by_condition for e in episodes):
        value = _value(episode, named=named, of=None)
        if isinstance(value, NotComparable):
            not_comparable += 1
        elif value <= tolerance:
            met += 1
        else:
            not_met.append(
                NotMet(
                    experiment_id=policy.reported.experiment_id,
                    episode=episode.number,
                    condition=episode.condition,
                    seed=episode.seed,
                    value=value,
                )
            )
    return PolicyFeasibility(
        policy=policy.label, met=met, not_met=tuple(not_met), not_comparable=not_comparable
    )


def _reads(
    definition: MeasureDefinition,
    instrument: Instrument,
    aggregation: Aggregation,
    quantity: str | None = None,
) -> bool:
    """Whether a whole measure is the aggregation of the instrument's
    quantity, any quantity unless one is named."""
    source = definition.source
    return (
        isinstance(source, FromInstrument)
        and source.instrument == instrument
        and quantity in {None, source.quantity}
        and definition.aggregation == aggregation
        and definition.by is None
    )


def _trade_off(
    compared: Sequence[MeasureDefinition],
    measures: Sequence[MeasureReported],
    policies: Sequence[_Policy],
) -> TradeOff:
    """The heat given against the hours outside the band, from the policies'
    means over the conditions: drawn when the benchmark compares one heat
    given and hours outside the temperature's band, one measure a goal."""
    heat = [d for d in compared if _reads(d, Instrument.HEAT_GIVEN, Aggregation.TOTAL)]
    hours = [
        d
        for d in compared
        if _reads(d, Instrument.HOUSE_AIR, Aggregation.HOURS_OUTSIDE, AIR_TEMPERATURE)
    ]
    goals = [d.goal for d in hours]
    if len(heat) != 1 or not hours or len(set(goals)) != len(goals):
        return TradeOff(
            heat=heat[0].named if len(heat) == 1 else None,
            hours=tuple(d.named for d in hours),
            points=(),
            not_drawn="the benchmark compares no single heat given, or no hours outside the"
            " band, one a goal",
        )
    means = {
        (m.name, m.version): {values.policy: values.mean for values in m.values}
        for m in measures
        if m.of is None
    }
    points: dict[str, tuple[MeasureValue, MeasureValue]] = {}
    for policy in policies:
        outside = [means[(d.name, d.version)][policy.label] for d in hours]
        numbers = _numbers(outside)
        points[policy.label] = (
            means[(heat[0].name, heat[0].version)][policy.label],
            _not_comparable(outside) if numbers is None else fsum(numbers),
        )
    placed = {
        policy.label: (heat_given, outside)
        for policy in policies
        if policy.matched
        for heat_given, outside in [points[policy.label]]
        if not isinstance(heat_given, NotComparable) and not isinstance(outside, NotComparable)
    }
    front = pareto_front(placed)
    return TradeOff(
        heat=heat[0].named,
        hours=tuple(d.named for d in hours),
        points=tuple(
            TradeOffPoint(
                policy=label,
                heat=heat_given,
                hours_outside=outside,
                on_front=label in front if label in placed else None,
            )
            for label, (heat_given, outside) in points.items()
        ),
        not_drawn=None,
    )


def _priced(
    benchmark: Benchmark,
    definitions: Mapping[MeasureNamed, MeasureDefinition],
    policies: Sequence[_Policy],
) -> tuple[PricedRanking, ...]:
    """Each priced score the benchmark compares, worked out again at each
    scale of its penalty prices, and its matched policies ranked."""
    penalties = tuple(price.price_id for price in benchmark.prices if price.convention)
    rankings = []
    for definition in _compared(benchmark, definitions):
        if not isinstance(definition.source, FromMeasures):
            continue
        scored: dict[str, list[PricedAt]] = {policy.label: [] for policy in policies}
        for scale in PENALTY_SCALES:
            prices = {
                price.price_id: price.value * (scale if price.convention else STATED)
                for price in benchmark.prices
            }
            at_prices = partial(_priced_at, definition=definition, prices=prices)
            means = {policy.label: _values(policy, at_prices).mean for policy in policies}
            ranked = ranks(
                {
                    policy.label: score
                    for policy in policies
                    if policy.matched
                    and not isinstance(score := means[policy.label], NotComparable)
                }
            )
            for label, score in means.items():
                scored[label].append(PricedAt(scale=scale, score=score, rank=ranked.get(label)))
        rankings.append(
            PricedRanking(
                measure=definition.named,
                unit=definition.unit,
                prices=benchmark.prices,
                penalties=penalties,
                policies=tuple(
                    PolicyPriced(policy=label, at=tuple(at)) for label, at in scored.items()
                ),
                moved=_moved(scored),
            )
        )
    return tuple(rankings)


def _priced_at(
    episode: _Episode, *, definition: MeasureDefinition, prices: Mapping[str, float]
) -> MeasureValue:
    """An episode's priced score at `prices`, from its values of the
    measures it weighs."""
    assert isinstance(definition.source, FromMeasures)
    values = {
        term.measure: _value(episode, named=term.measure, of=None)
        for term in definition.source.terms
    }
    return priced_value(definition, values, prices)


def _moved(scored: Mapping[str, Sequence[PricedAt]]) -> tuple[RankMoved, ...]:
    """Each matched policy whose rank at half or double the penalty prices
    is not its rank at the stated ones."""
    moved = []
    for scale in PENALTY_SCALES:
        for label, at in scored.items():
            stated = next(each.rank for each in at if each.scale == STATED)
            rank = next(each.rank for each in at if each.scale == scale)
            if stated is not None and rank is not None and rank != stated:
                moved.append(RankMoved(scale=scale, policy=label, stated=stated, rank=rank))
    return tuple(moved)


def _experiment(read: _Directory) -> ExperimentReported:
    traced = [decision for episode in read.episodes for decision in episode.record.trace]
    return ExperimentReported(
        experiment_id=read.experiment_id,
        experiment_sha256=read.sha256,
        reference=None if read.reference is None else read.reference.reference_id,
        information=read.information,
        episodes=len(read.episodes),
        ran_with=_distinct(episode.record.software for episode in read.episodes),
        scored_with=_distinct(episode.scores.software for episode in read.episodes),
        decisions=len(traced),
        decisions_took_s=fsum(decision.took_s for decision in traced),
    )


def _distinct(software: Iterable[Software]) -> tuple[Software, ...]:
    return tuple(sorted(set(software), key=lambda each: each.model_dump_json()))


def _records(read: Sequence[_Directory], policies: Sequence[_Policy]) -> Iterator[RecordReported]:
    labels = {
        (policy.reported.experiment_id, policy.reported.policy): policy.label for policy in policies
    }
    for d in read:
        for episode in d.episodes:
            yield RecordReported(
                experiment_id=d.experiment_id,
                episode=episode.number,
                policy=labels[(d.experiment_id, episode.policy)],
                condition=episode.condition,
                seed=episode.seed,
                record_digest=episode.record.digest,
            )
