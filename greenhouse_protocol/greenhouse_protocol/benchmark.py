"""A benchmark's measures, and an episode's scores (P25, decision 0081).

A measure is a definition before it is a number: a packaged file, read
through `MeasureDefinition`, which names

- **its name and version:** a published version never changes, and a
  correction is a new version;
- **its class** (`MeasureClass`): `climate`, `record` (what the episode's
  record alone says), `crop`, `economic`, or `priced` (other measures
  weighed in money);
- **what it measures,** its unit and its denominators, and what its value
  is broken down by, if anything (each device, each status);
- **its window and aggregation:** over the episode, or the episode less the
  warm-up its benchmark states; summed, integrated through time, counted,
  or a quantile; for a constraint, the benchmark's goal whose bounds and
  hours it is scored against; and how a quantity sampled through time is
  taken between its samples;
- **its source:** a field of the episode's record, one of the evaluator's
  instruments by name (decision 0082), or, for a priced score, the
  measures it weighs, each at a price of its benchmark's, by name;
- **what it leaves out,** in words;
- **its digest** (`MeasureDefinition.digest`): the SHA-256 of its JSON,
  keys sorted, as an episode's settings are digested.

An episode's scores (`EpisodeScores`) are a record of their own, beside the
episode's and never inside its digest: the record's digest, the benchmark's
name, version and digest, or none for an episode scored on no benchmark,
each measure's name, version, digest and value, and the evaluator's
software. A value is a number, or *not comparable* with its reason
(`NotComparable`).

What a benchmark of a class compares, and what it may only report, is
`refused_by_class`'s rule. The arithmetic each definition implies is in
`greenhouse_protocol.measuring`.

A benchmark is a file too, read through `Benchmark`, named and versioned,
with its digest, frozen before any baseline is scored on it:

- **its scenario,** by its id and layout, each model it runs by part, name
  and version, and its file's SHA-256 when it is not packaged;
- **its conditions,** split in two: *tuning*, on which a baseline with
  settings to choose may be tuned, and *held-out*, run once for a result;
- **its episodes:** their end, the warm-up their measures leave out, how
  often a policy is given its sensors' readings, the bounds of a policy's
  cadence, its compute budget, and the information budget every matched
  policy is given;
- **its principal and that principal's grants,** the same for every policy;
- **its goals,** given to each policy in its context, each constraint with
  the tolerance an episode meets it within;
- **its prices,** each with its source and date, a penalty's a convention it
  states;
- **its measures,** each *compared* or *reported*;
- **its references:** runs reported beside the matched policies and never
  ranked with them, each privileged or an oracle, with the departures from
  the benchmark it alone may make, its own scenario or its own budget.

`Benchmark.refusals` says why a benchmark's file is not one, against the
measures' definitions. A change to a benchmark is a new version, and
results on two versions are not compared.
"""

from collections.abc import Mapping, Sequence
from datetime import date
from enum import StrEnum
from functools import cache
from importlib.resources import files
from typing import Annotated, Final, Literal, Self

from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    FiniteFloat,
    NonNegativeFloat,
    PositiveFloat,
    PositiveInt,
    StringConstraints,
    model_validator,
)

from greenhouse_protocol.actions import Identifier
from greenhouse_protocol.authorisation import Grant
from greenhouse_protocol.budget import InformationBudget, Name, Sha256
from greenhouse_protocol.context import Goal, GoalSense
from greenhouse_protocol.experiment import Condition, ModelRan, Software, settings_sha256
from greenhouse_protocol.plan import Principal

# The formats of a definition and of an episode's scores, changed when a
# reader of the last could misread them.
MEASURE_DEFINITION_VERSION: Final = 1
EPISODE_SCORES_VERSION: Final = 1
BENCHMARK_FILE_VERSION: Final = 1
# A measure's name, as its file and every score name it: lower case words
# joined by hyphens.
type MeasureName = Annotated[str, StringConstraints(pattern=r"^[a-z0-9]+(-[a-z0-9]+)*$")]
# The packaged definitions' folder in the package, one file a version,
# named `<name>.v<version>.json`.
MEASURES_DIR: Final = "measures"


class MeasureClass(StrEnum):
    CLIMATE = "climate"  # the house's air, its heat and its equipment
    RECORD = "record"  # what the episode's record alone says
    CROP = "crop"  # the crop model's outputs: predictions
    ECONOMIC = "economic"  # fuel, electricity, cost, margin: not modelled yet
    PRICED = "priced"  # other measures weighed in money


class Per(StrEnum):
    """What a measure's value is divided by."""

    FLOOR_M2 = "floor_m2"  # the house's floor area, in m²
    DAY = "day"  # the days its window lasts


class By(StrEnum):
    """What a measure's value is broken down by, one value each."""

    DEVICE = "device"
    STATUS = "status"  # an action's outcome's status


class MeasureWindow(StrEnum):
    EPISODE = "episode"  # from the episode's start to its end
    AFTER_WARM_UP = "after_warm_up"  # less the warm-up its benchmark states


class Aggregation(StrEnum):
    """How a measure makes one value of its source, over its window."""

    # The amounts given at moments within the window, summed.
    TOTAL = "total"
    # The quantity integrated through time, in its unit-hours.
    INTEGRAL = "integral"
    # The hours the quantity is outside its goal's bounds.
    HOURS_OUTSIDE = "hours_outside"
    # How far outside its goal's bounds the quantity is, integrated through
    # time, in its unit-hours.
    INTEGRAL_OUTSIDE = "integral_outside"
    # The times the quantity changes value within the window.
    CHANGES = "changes"
    # The records counted: those true, or those of each kind it is by.
    COUNT = "count"
    # A quantile of the values, by linear interpolation between the closest
    # ranks; 0.5 the median, 1 the largest.
    QUANTILE = "quantile"
    # The measures it weighs, each times its price, summed.
    WEIGHTED_SUM = "weighted_sum"


# The aggregations of a quantity through time, and those against a goal's bounds.
THROUGH_TIME: Final = frozenset(
    {Aggregation.INTEGRAL, Aggregation.HOURS_OUTSIDE, Aggregation.INTEGRAL_OUTSIDE}
)
AGAINST_A_GOAL: Final = frozenset({Aggregation.HOURS_OUTSIDE, Aggregation.INTEGRAL_OUTSIDE})


class BetweenSamples(StrEnum):
    """How a quantity sampled through time is taken between its samples."""

    # Each sample's value holds until the next, the last until the window's end.
    HELD = "held"


class RecordField(StrEnum):
    """A field of the episode's record a `record` measure is made from."""

    OUTCOME_STATUS = "outcomes.status"
    DECISION_SKIPPED = "trace.skipped"
    DECISION_TIME = "trace.took_s"


class Instrument(StrEnum):
    """The evaluator's instruments, which read an episode's truth once its
    policy has stopped (decision 0082)."""

    HOUSE_AIR = "house_air"  # the house's air through time, every minute
    HEAT_GIVEN = "heat_given"  # the heaters' heat to the air
    EQUIPMENT_STATES = "equipment_states"  # each device's level, and its switches
    HARVEST = "harvest"  # the run's harvest events


class FromRecord(BaseModel):
    """A measure made from a field of the episode's record."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: Literal["record"] = "record"
    field: RecordField


class FromInstrument(BaseModel):
    """A measure made from one quantity of one of the evaluator's instruments,
    such as the house air's `temperature`."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: Literal["instrument"] = "instrument"
    instrument: Instrument
    quantity: Identifier


class MeasureNamed(BaseModel):
    """A measure as another names it: its name and version."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    name: MeasureName
    version: PositiveInt


class PricedTerm(BaseModel):
    """One measure a priced score weighs, at its benchmark's price by name."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    measure: MeasureNamed
    price: Identifier


class FromMeasures(BaseModel):
    """A priced score's source: the measures it weighs, each at its price."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    kind: Literal["measures"] = "measures"
    terms: Annotated[tuple[PricedTerm, ...], Field(min_length=1)]

    @model_validator(mode="after")
    def _each_measure_once(self) -> Self:
        named = [term.measure for term in self.terms]
        if len(set(named)) != len(named):
            raise ValueError("a priced score weighs each measure once")
        return self


type MeasureSource = Annotated[
    FromRecord | FromInstrument | FromMeasures, Field(discriminator="kind")
]


class MeasureDefinition(BaseModel):
    """A measure, as its file defines it: see the module."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    definition_version: Literal[1] = MEASURE_DEFINITION_VERSION
    name: MeasureName
    version: PositiveInt
    measure_class: MeasureClass
    description: Name
    unit: Name
    per: tuple[Per, ...] = ()
    by: By | None = None
    window: MeasureWindow
    aggregation: Aggregation
    # The quantile it takes, for a quantile alone.
    quantile: Annotated[float, Field(ge=0, le=1)] | None = None
    # The benchmark's constraint whose bounds, and hours of the day, it is
    # scored against, for an aggregation against a goal alone.
    goal: Identifier | None = None
    # For an aggregation through time alone.
    between_samples: BetweenSamples | None = None
    source: MeasureSource
    leaves_out: Name

    @model_validator(mode="after")
    def _its_parts_agree(self) -> Self:
        priced = self.measure_class == MeasureClass.PRICED
        if priced != isinstance(self.source, FromMeasures):
            raise ValueError("a priced measure, and it alone, weighs other measures")
        if priced != (self.aggregation == Aggregation.WEIGHTED_SUM):
            raise ValueError("a priced measure, and it alone, is a weighted sum")
        if (self.measure_class == MeasureClass.RECORD) != isinstance(self.source, FromRecord):
            raise ValueError("a record measure, and it alone, is made from the record")
        if isinstance(self.source, FromRecord) and self.window != MeasureWindow.EPISODE:
            raise ValueError("a record measure is over the whole episode")
        if (self.aggregation == Aggregation.QUANTILE) != (self.quantile is not None):
            raise ValueError("a quantile, and it alone, names the quantile it takes")
        if (self.aggregation in AGAINST_A_GOAL) != (self.goal is not None):
            raise ValueError("a measure against a goal's bounds, and it alone, names its goal")
        if (self.aggregation in THROUGH_TIME) != (self.between_samples is not None):
            raise ValueError(
                "a measure through time, and it alone, says how it is taken between samples"
            )
        if len(set(self.per)) != len(self.per):
            raise ValueError("a measure is divided by each denominator once")
        return self

    @property
    def named(self) -> MeasureNamed:
        return MeasureNamed(name=self.name, version=self.version)

    @property
    def digest(self) -> str:
        """The SHA-256 of its JSON, every field written and keys sorted, as an
        episode's settings are digested: that of its packaged file, which
        writes every field."""
        return settings_sha256(self.model_dump(mode="json"))


def read_measure(text: str) -> MeasureDefinition:
    """A definition from its file's JSON."""
    return MeasureDefinition.model_validate_json(text)


@cache
def packaged_measures() -> tuple[MeasureDefinition, ...]:
    """The definitions packaged with the protocol, by name then version; each
    file is named for its definition's name and version."""
    measures = []
    for path in files("greenhouse_protocol").joinpath(MEASURES_DIR).iterdir():
        if not path.name.endswith(".json"):
            continue
        measure = read_measure(path.read_text(encoding="utf-8"))
        if path.name != f"{measure.name}.v{measure.version}.json":
            raise ValueError(f"{path.name} defines {measure.name} version {measure.version}")
        measures.append(measure)
    return tuple(sorted(measures, key=lambda measure: (measure.name, measure.version)))


def packaged_measure(name: str, version: int) -> MeasureDefinition:
    """One packaged definition, by name and version."""
    for measure in packaged_measures():
        if (measure.name, measure.version) == (name, version):
            return measure
    raise KeyError(f"no packaged measure {name!r} at version {version}")


class NotComparable(BaseModel):
    """A value a measure cannot give with a common basis, and why."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    not_comparable: Name


type MeasureValue = FiniteFloat | NotComparable


class MeasureScored(BaseModel):
    """A measure's value for an episode: the measure by name, version and
    digest, what the value is of when the measure is broken down (a device's
    id, a status), and the value."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    name: MeasureName
    version: PositiveInt
    digest: Sha256
    of: Name | None = None
    value: MeasureValue


class BenchmarkNamed(BaseModel):
    """A benchmark as a score names it: its name, version and digest."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    name: Name
    version: PositiveInt
    digest: Sha256


class EpisodeScores(BaseModel):
    """An episode's scores: see the module."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    scores_version: Literal[1] = EPISODE_SCORES_VERSION
    record_digest: Sha256
    # None for an episode scored on no benchmark: on the packaged measures,
    # with no goal, warm-up or price of a benchmark's (P25.3).
    benchmark: BenchmarkNamed | None
    measures: tuple[MeasureScored, ...]
    software: Software

    @model_validator(mode="after")
    def _one_value_each(self) -> Self:
        keys = [(scored.name, scored.version, scored.of) for scored in self.measures]
        if len(set(keys)) != len(keys):
            raise ValueError("an episode's scores give each measure one value, or one per part")
        digests: dict[tuple[str, int], str] = {}
        for scored in self.measures:
            if digests.setdefault((scored.name, scored.version), scored.digest) != scored.digest:
                raise ValueError(f"measure {scored.name!r} is named with two digests")
        return self


def scored(
    definition: MeasureDefinition, value: MeasureValue, *, of: str | None = None
) -> MeasureScored:
    """A value, named with the definition that gave it."""
    return MeasureScored(
        name=definition.name,
        version=definition.version,
        digest=definition.digest,
        of=of,
        value=value,
    )


class BenchmarkClass(StrEnum):
    """What a benchmark compares. Crop and economic benchmarks wait for crop
    models validated (decision 0060) and measures that state their basis
    (decision 0062)."""

    CLIMATE = "climate"


class MeasureRole(StrEnum):
    COMPARED = "compared"  # compared, ranked and priced across policies
    REPORTED = "reported"  # shown beside each policy's scores, never compared


# What a benchmark of each class compares, and what it may only report.
COMPARED_IN: Final[Mapping[BenchmarkClass, frozenset[MeasureClass]]] = {
    BenchmarkClass.CLIMATE: frozenset(
        {MeasureClass.CLIMATE, MeasureClass.RECORD, MeasureClass.PRICED}
    ),
}
REPORTED_IN: Final[Mapping[BenchmarkClass, frozenset[MeasureClass]]] = {
    BenchmarkClass.CLIMATE: COMPARED_IN[BenchmarkClass.CLIMATE] | {MeasureClass.CROP},
}


def refused_by_class(
    benchmark_class: BenchmarkClass,
    measures: Sequence[tuple[MeasureDefinition, MeasureRole]],
) -> tuple[str, ...]:
    """Why a benchmark of its class may not name its measures as it does:
    nothing when it may. A measure is compared only if its class is one the
    benchmark's compares, and reported only if its class is one it may
    report; a priced measure weighs only measures the benchmark names and
    compares the class of, so a crop's prediction is never priced."""
    named = {definition.named: definition for definition, _ in measures}
    refusals = []
    for definition, role in measures:
        allowed = (COMPARED_IN if role == MeasureRole.COMPARED else REPORTED_IN)[benchmark_class]
        if definition.measure_class not in allowed:
            refusals.append(
                f"a {benchmark_class} benchmark does not take {definition.name!r},"
                f" of the {definition.measure_class} class, as {role}"
            )
        if isinstance(definition.source, FromMeasures):
            for term in definition.source.terms:
                weighed = named.get(term.measure)
                if weighed is None:
                    refusals.append(
                        f"{definition.name!r} weighs {term.measure.name!r} version"
                        f" {term.measure.version}, which the benchmark does not name"
                    )
                elif weighed.measure_class not in COMPARED_IN[benchmark_class]:
                    refusals.append(
                        f"{definition.name!r} weighs {weighed.name!r}, of the"
                        f" {weighed.measure_class} class, which a {benchmark_class} benchmark"
                        " does not compare"
                    )
    return tuple(refusals)


def _named_once(kind: str, names: Sequence[object]) -> None:
    repeated = sorted({str(name) for name in names if names.count(name) > 1})
    if repeated:
        raise ValueError(f"a benchmark names {kind} more than once: {repeated}")


class Information(StrEnum):
    """What a policy is given to decide with, against what every matched
    policy is (decisions 0061 and 0081)."""

    MATCHED = "matched"  # the observations, the clock and the benchmark's budget
    PRIVILEGED = "privileged"  # it reads what no policy may, such as the true air
    ORACLE = "oracle"  # it is given what no one could know then, such as the weather to come


class BenchmarkScenario(BaseModel):
    """The scenario a benchmark's episodes run: its id and layout, each
    model it runs, by part, name and version, with the parameter set it
    runs with where it names one, and its file's SHA-256 when it is not
    packaged with the simulator."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    scenario_id: Name
    layout: Name
    models: Annotated[tuple[ModelRan, ...], Field(min_length=1)]
    file_sha256: Sha256 | None = None

    @model_validator(mode="after")
    def _each_part_once(self) -> Self:
        _named_once("a scenario's parts", [model.part for model in self.models])
        return self


class BenchmarkConditions(BaseModel):
    """A benchmark's conditions: those a baseline may be tuned on, and those
    held out, run once for a result. No condition is both."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    tuning: Annotated[tuple[Condition, ...], Field(min_length=1)]
    held_out: Annotated[tuple[Condition, ...], Field(min_length=1)]

    @model_validator(mode="after")
    def _held_out_apart(self) -> Self:
        _named_once("conditions", [*self.tuning, *self.held_out])
        return self


class CadenceBounds(BaseModel):
    """The least and the most time a policy may leave between its decisions,
    in seconds."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    least_s: PositiveFloat
    most_s: PositiveFloat

    @model_validator(mode="after")
    def _a_range(self) -> Self:
        if self.most_s < self.least_s:
            raise ValueError("a cadence's bounds end below where they start")
        return self

    def holds(self, every_s: float) -> bool:
        return self.least_s <= every_s <= self.most_s


class BenchmarkEpisodes(BaseModel):
    """A benchmark's episodes: their end and the warm-up their measures leave
    out, in seconds from the run's start; how often a policy is given its
    sensors' readings, each sample taken at a multiple of it from the run's
    start; the bounds of a policy's cadence; the compute each decision is
    given, in seconds; and the information budget every matched policy is
    given, which gives no truth."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    end_s: PositiveFloat
    warm_up_s: NonNegativeFloat
    observations_every_s: PositiveFloat
    cadence: CadenceBounds
    compute_budget_s: PositiveFloat
    budget: InformationBudget

    @model_validator(mode="after")
    def _measured_after_warm_up(self) -> Self:
        if self.warm_up_s >= self.end_s:
            raise ValueError("an episode's warm-up ends before the episode does")
        if self.budget.gives_the_truth():
            raise ValueError(
                "the budget every matched policy is given gives no truth: an oracle's is"
                " a reference's own"
            )
        return self


class BenchmarkGoal(BaseModel):
    """A goal of a benchmark's, as each policy's context gives it; and, for a
    constraint, the tolerance an episode meets it within: how far outside
    its bounds the quantity may go, integrated through its hours, in its
    unit-hours, zero or more."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    goal: Goal
    tolerance: NonNegativeFloat | None = None

    @model_validator(mode="after")
    def _tolerance_of_a_constraint(self) -> Self:
        if (self.goal.sense == GoalSense.WITHIN) != (self.tolerance is not None):
            raise ValueError(
                f"goal {self.goal.goal_id!r} states a tolerance exactly when it is a constraint"
            )
        return self


class PriceSource(BaseModel):
    """Where a price, or a value it is worked out from, comes from: a
    publication, a dataset or the benchmark's own statement, its address
    where it has one, and the date its value is of."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    citation: Name
    address: Name | None = None
    date: date


class PriceInput(BaseModel):
    """A value a price is worked out from, such as a fuel's price, its
    calorific value or a boiler's efficiency, with its unit and source."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    name: Name
    value: FiniteFloat
    unit: Name
    source: PriceSource


class Price(BaseModel):
    """A price a priced score weighs a measure at: its value and unit, what
    it is, its source and date, and the values it is worked out from. A
    penalty's price is a convention the benchmark states, not a loss a
    greenhouse measured, and says so."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    price_id: Identifier
    value: NonNegativeFloat
    unit: Name
    description: Name
    convention: bool = False
    source: PriceSource
    inputs: tuple[PriceInput, ...] = ()


class BenchmarkMeasure(BaseModel):
    """A measure a benchmark names, by name and version, and its role."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    measure: MeasureNamed
    role: MeasureRole


class BenchmarkReference(BaseModel):
    """A reference run on a benchmark beside its matched policies and never
    ranked with them: privileged or an oracle, and the departures it alone
    may make from the benchmark, each none when it makes none: its own
    scenario, such as the house with its controller's loops; its own
    information budget, an oracle's, which gives the truth; and its own
    compute budget."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    reference_id: Identifier
    information: Information
    description: Name
    scenario: BenchmarkScenario | None = None
    budget: InformationBudget | None = None
    compute_budget_s: PositiveFloat | None = None

    @model_validator(mode="after")
    def _labelled_by_what_it_is_given(self) -> Self:
        if self.information == Information.MATCHED:
            raise ValueError(
                f"reference {self.reference_id!r} is privileged or an oracle: a matched"
                " policy is no reference"
            )
        oracle = self.budget is not None and self.budget.gives_the_truth()
        if (self.information == Information.ORACLE) != oracle:
            raise ValueError(
                f"reference {self.reference_id!r} is an oracle exactly when its budget gives"
                " the truth"
            )
        return self


class Benchmark(BaseModel):
    """A benchmark, as its file holds it: see the module."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    benchmark_version: Literal[1] = BENCHMARK_FILE_VERSION
    name: MeasureName
    version: PositiveInt
    benchmark_class: BenchmarkClass
    description: Name
    scenario: BenchmarkScenario
    conditions: BenchmarkConditions
    episodes: BenchmarkEpisodes
    principal: Principal
    grants: Annotated[tuple[Grant, ...], Field(min_length=1)]
    goals: tuple[BenchmarkGoal, ...] = ()
    prices: tuple[Price, ...] = ()
    measures: Annotated[tuple[BenchmarkMeasure, ...], Field(min_length=1)]
    references: tuple[BenchmarkReference, ...] = ()

    @model_validator(mode="after")
    def _each_named_once(self) -> Self:
        _named_once("goals", [goal.goal.goal_id for goal in self.goals])
        _named_once("prices", [price.price_id for price in self.prices])
        _named_once("measures", [measure.measure for measure in self.measures])
        _named_once("references", [reference.reference_id for reference in self.references])
        return self

    @property
    def digest(self) -> str:
        """The SHA-256 of its JSON, every field written and keys sorted, as a
        measure's definition is digested."""
        return settings_sha256(self.model_dump(mode="json"))

    @property
    def named(self) -> BenchmarkNamed:
        return BenchmarkNamed(name=self.name, version=self.version, digest=self.digest)

    def context_goals(self) -> tuple[Goal, ...]:
        """Its goals, as each policy's context gives them."""
        return tuple(goal.goal for goal in self.goals)

    def goal(self, goal_id: str) -> BenchmarkGoal | None:
        return next((goal for goal in self.goals if goal.goal.goal_id == goal_id), None)

    def price_values(self) -> dict[str, float]:
        """Each price's value, by its id, as a priced score weighs at."""
        return {price.price_id: price.value for price in self.prices}

    def reference(self, reference_id: str) -> BenchmarkReference | None:
        return next((ref for ref in self.references if ref.reference_id == reference_id), None)

    def refusals(
        self, definitions: Mapping[MeasureNamed, MeasureDefinition] | None = None
    ) -> tuple[str, ...]:
        """Why its file is not a benchmark's, against the measures'
        definitions, the packaged ones by default: nothing when it is one.
        Each measure it names is defined; its class's rule holds
        (`refused_by_class`); a measure against a goal is scored against one
        of its constraints; and a priced score weighs at its prices."""
        if definitions is None:
            definitions = {definition.named: definition for definition in packaged_measures()}
        refusals = [
            f"no measure {named.measure.name!r} at version {named.measure.version} is defined"
            for named in self.measures
            if named.measure not in definitions
        ]
        defined = [
            (definitions[named.measure], named.role)
            for named in self.measures
            if named.measure in definitions
        ]
        refusals += refused_by_class(self.benchmark_class, defined)
        prices = self.price_values()
        for definition, _ in defined:
            if definition.goal is not None:
                goal = self.goal(definition.goal)
                if goal is None or goal.goal.sense != GoalSense.WITHIN:
                    refusals.append(
                        f"{definition.name!r} is scored against constraint"
                        f" {definition.goal!r}, which the benchmark does not state"
                    )
            if isinstance(definition.source, FromMeasures):
                refusals += [
                    f"{definition.name!r} weighs at price {term.price!r}, which the benchmark"
                    " does not state"
                    for term in definition.source.terms
                    if term.price not in prices
                ]
        return tuple(refusals)


def read_benchmark(text: str) -> Benchmark:
    """A benchmark from its file's JSON."""
    return Benchmark.model_validate_json(text)
