"""A benchmark run's figures, drawn from its report's JSON and, for the air's
course, from its records run again (decisions 0081 and 0082).

    python -m research.benchmarks.figures traces REPORT RESULTS... \\
        --condition N --policies LABEL... --authorisation FILE --out TRACES
    python -m research.benchmarks.figures draw REPORT --traces TRACES \\
        --highlight LABEL... [--air LABEL...] [--benchmark FILE] --out FIGURES
    python -m research.benchmarks.figures sides REPORT TRACES... \\
        [--benchmark FILE] --out SIDES

`REPORT` is the report's `report.json` (`greenhouse_sim.evaluation
report`), `RESULTS` the experiments' directories it was made from, and a
`LABEL` a policy's in the report: `P3`, or a reference's id. `FILE` is the
benchmark's file, for a report on a benchmark not packaged.

- **`traces`** finds each named policy's episode on condition `N` among
  the report's records, checks its record against the digest the report
  gives it, runs it again from what it names, as `python -m
  greenhouse_sim.experiment check` does, and refuses it unless it replays
  to that digest. It then writes, to `TRACES/<label>.json`, the house's air
  every minute, as the evaluator's instrument reads it
  (`evaluation.instruments.house_air`), and the outside air's temperature
  at the same moments.
- **`draw`** writes three figures, each as PDF and as PNG, the same bytes
  for the same inputs and matplotlib:
  - `priced`: (a) each policy's priced score on each condition and its mean,
    at the stated prices, on a log scale unless a score is zero or less;
    (b) each highlighted matched policy's difference from the comparator,
    condition by condition, with the mean's interval where the report
    gives one;
    (c) the highlighted policies' and the references' means with the
    penalty prices at half, as stated and double. What a panel leaves out
    it names, with its values.
  - `trade_off`: each policy's heat given against its hours with the air
    outside its band, by day and by night summed, on each condition and
    their mean, the matched policies no other beats on both joined.
  - `air`, from the traces: each traced policy's house air on the
    condition, against the benchmark's bands in the hours they hold, its
    warm-up shaded, with the hours outside each band it was scored on. A
    trace is refused unless it is of an episode the report gives, by its
    policy, condition, experiment, episode and record's digest.

- **`sides`** reads traces, of any conditions (`TRACES...`, each a
  `traces` directory), and gives, for each trace and each temperature band
  it is scored against, how far its air is below the band's foot and how
  far above its top: K·h and hours, in the band's hours after the warm-up,
  each minute's air held to the next, as the measure is scored
  (`measuring.held`). The band's measure adds the two, and keeps neither
  apart. Each trace is refused unless it is of a record the report gives,
  and unless its two sides add to the report's own value of the band's
  measure on its condition. It writes `sides.json` and `sides.md`, each
  policy's means over its conditions and each condition's, into `SIDES`.

Every number drawn is the report's, or the traces' read from a record
that replays to the report's digest; each mean drawn is checked against
the report's own. The highlighted policies, three at most, take a colour
each; the others are drawn in grey, and every policy is named on the
figure.
"""

import argparse
import json
import math
import multiprocessing
import sys
from collections.abc import Callable, Sequence
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from statistics import fmean
from typing import Any, Final, Literal

import matplotlib as mpl

mpl.use("Agg")

import matplotlib.pyplot as plt
from greenhouse_protocol.benchmark import (
    Benchmark,
    Information,
    MeasureNamed,
    MeasureValue,
    NotComparable,
    read_benchmark,
)
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.measuring import Interval, held, within_hours
from greenhouse_sim.core.clock import DAY_S
from greenhouse_sim.evaluation.experiment_directory import EPISODES, EXPERIMENT_FILE
from greenhouse_sim.evaluation.instruments import house_air
from greenhouse_sim.evaluation.report import (
    BenchmarkReport,
    MeasureReported,
    PolicyReported,
    PricedRanking,
)
from greenhouse_sim.experiment import (
    Episode,
    EpisodeCarriedOut,
    PolicyEntry,
    carry_out_episode,
    made_from,
)
from greenhouse_sim.experiment.paired import Experiment
from greenhouse_sim.services.climate_runs import climate_run
from greenhouse_sim.services.gateway import authorisation_file
from greenhouse_sim.services.simulator import Simulator
from matplotlib.axes import Axes
from matplotlib.figure import Figure
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator
from matplotlib.transforms import Bbox
from matplotlib.typing import RcKeyType
from pydantic import BaseModel, ConfigDict

from greenhouse_sim.benchmarks import benchmark_named

# The traces' format, changed when a reader of the last could misread it.
TRACE_VERSION: Final = 1
# The highlighted policies' colours, in this order, and the most there are:
# three hues told apart by every reader, colour-blind or not, on a white
# page; each mark carries its policy's name as well.
HIGHLIGHTS: Final = ("#2a78d6", "#eb6834", "#1baf7a")
# Ink and chrome: text, secondary text, a policy not highlighted, the
# gridlines and the axes.
INK: Final = "#0b0b0b"
SECONDARY: Final = "#52514e"
MUTED: Final = "#898781"
GRID: Final = "#e1e0d9"
AXIS: Final = "#c3c2b7"
# The bands' fills, by day and by night, and the warm-up's.
DAY_BAND: Final = "#f1efe6"
NIGHT_BAND: Final = "#dcdad0"
WARM_UP: Final = "#f4f4f2"
# Sizes, in inches and points: a figure across a page's two columns, one
# across one; text; the marks.
WIDE_IN: Final = 7.2
NARROW_IN: Final = 3.5
PRICED_HEIGHT_IN: Final = 3.1
TRADE_OFF_HEIGHT_IN: Final = 3.7
AIR_PANEL_HEIGHT_IN: Final = 1.35
AIR_EXTRA_HEIGHT_IN: Final = 0.6
FONT_PT: Final = 7.5
SMALL_PT: Final = 6.5
MEAN_MARKER: Final = 34.0
LINE_MARKER_PT: Final = 3.5
CONDITION_MARKER: Final = 9.0
CONDITION_ALPHA: Final = 0.55
LINE_PT: Final = 1.0
THIN_PT: Final = 0.6
# The house air's line, a reading a minute: thin, so that its swings show.
AIR_LINE_PT: Final = 0.5
# The air figure's temperature ticks, every so many °C.
AIR_TICK_C: Final = 5.0
PNG_DPI: Final = 300
# A panel's limits beyond its data, as a share of their range, and as a
# factor on a log axis; and the room after the highest score for the means'
# values, as a share of a linear axis's range.
PAD: Final = 0.06
LOG_PAD: Final = 1.15
LINEAR_LABELS_ROOM: Final = 0.25
# A log axis's ticks, at these times each power of ten.
LOG_STEPS: Final = (1, 2, 5)
# The space between the matched policies' rows and the references', in rows;
# and the room the names at the lines' ends take, in places of a scale.
REFERENCES_GAP: Final = 0.6
SCALE_LABELS_ROOM: Final = 2.6
# Where a name is put beside its point, in order of preference: an offset
# in points, and its alignment. Beside a point anywhere, or after a line's
# end.
BESIDE_A_POINT: Final = (
    (5.0, 3.0, "left", "bottom"),
    (-5.0, 3.0, "right", "bottom"),
    (5.0, -3.0, "left", "top"),
    (-5.0, -3.0, "right", "top"),
    (0.0, 7.0, "center", "bottom"),
    (0.0, -7.0, "center", "top"),
)
AT_LINE_END: Final = (
    (6.0, 0.0, "left", "center"),
    (6.0, 5.0, "left", "center"),
    (6.0, -5.0, "left", "center"),
    (6.0, 10.0, "left", "center"),
    (6.0, -10.0, "left", "center"),
)
# A footnote's place: from the figure's left edge, as a share of its width,
# and from its bottom, in inches.
FOOTNOTE_LEFT: Final = 0.01
FOOTNOTE_BOTTOM_IN: Final = 0.05
POINTS_PER_INCH: Final = 72.0
MINUS: Final = "\u2212"
# The tolerance a mean drawn is checked to agree with the report's within,
# relative: they are the same sums, added in another order.
AGREE: Final = 1e-9
HOUR_S: Final = 3600.0
# The scale at which the penalty prices are as the benchmark states them.
STATED: Final = 1.0
# The goal a benchmark's air figure reads, and the instrument's quantity.
AIR_TEMPERATURE_UNIT: Final = "°C"
# How a price's unit names its currency: its first word.
CURRENCY_WORD: Final = "currency"


class _Model(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)


class AirTrace(_Model):
    """A policy's episode on one condition, run again from its record: the
    house's air at each of `times_s`, in seconds from the run's start,
    every minute and at the episode's end, and the outside air's
    temperature at the same moments."""

    trace_version: Literal[1] = TRACE_VERSION
    policy: str
    experiment_id: str
    episode: int
    condition: int
    record_digest: str
    times_s: tuple[float, ...]
    air_temperature_c: tuple[float, ...]
    air_relative_humidity_pct: tuple[float, ...]
    outside_temperature_c: tuple[float, ...]


# -- traces --------------------------------------------------------------


@dataclass(frozen=True)
class _Traced:
    """What one trace is made from: the policy's label, its record's file,
    the place the report gives it, and the authorisation it runs under."""

    policy: str
    record: Path
    experiment_id: str
    episode: int
    condition: int
    digest: str
    authorisation: Path


def run_again(simulator: Simulator, record: EpisodeRecord) -> EpisodeCarriedOut:
    """A record's episode run again from what it names, with the run it
    carries out, as `python -m greenhouse_sim.experiment check` runs it
    (`experiment.paired.check_record`); refused unless it replays to the
    record's digest, which a difference in how it is run again would
    change."""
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
    again = carry_out_episode(simulator, episode, place=record.place)
    if again.record.digest != record.digest:
        raise ValueError(
            f"it replays to another digest: the record's {record.digest},"
            f" again {again.record.digest}"
        )
    return again


def _trace(traced: _Traced) -> AirTrace:
    record = EpisodeRecord.model_validate_json(traced.record.read_bytes())
    if record.digest != traced.digest:
        raise ValueError(
            f"{traced.record} is not the report's record: its digest is {record.digest},"
            f" the report's {traced.digest}"
        )
    with Simulator(authorisation=authorisation_file(traced.authorisation)) as simulator:
        again = run_again(simulator, record)
        end_s = record.run.episode_end_s
        air = house_air(simulator, again.run, end_s)
        weather = climate_run(simulator, again.run)[1].run.weather
        outside = tuple(weather.at(moment).air_temperature_c for moment in air.times_s)
    return AirTrace(
        policy=traced.policy,
        experiment_id=traced.experiment_id,
        episode=traced.episode,
        condition=traced.condition,
        record_digest=record.digest,
        times_s=air.times_s,
        air_temperature_c=air.temperature_c,
        air_relative_humidity_pct=air.relative_humidity_pct,
        outside_temperature_c=outside,
    )


def _directories(results: Sequence[Path]) -> dict[str, Path]:
    """The experiments' directories by their experiment's id."""
    found: dict[str, Path] = {}
    for directory in results:
        experiment = Experiment.model_validate_json((directory / EXPERIMENT_FILE).read_bytes())
        if experiment.experiment_id in found:
            raise ValueError(f"two directories hold experiment {experiment.experiment_id!r}")
        found[experiment.experiment_id] = directory
    return found


def traced(
    report: BenchmarkReport,
    results: Sequence[Path],
    *,
    condition: int,
    policies: Sequence[str],
    authorisation: Path,
) -> list[_Traced]:
    """What each policy's trace on `condition` is made from: its one
    record there, as the report gives it, in its experiment's directory.
    Refused for a policy the report does not name, or with no record, or
    more than one (a stochastic policy's seeds), on the condition."""
    directories = _directories(results)
    labels = {policy.label for policy in report.policies}
    made: list[_Traced] = []
    for label in policies:
        if label not in labels:
            raise ValueError(f"the report names no policy {label!r}")
        records = [
            each for each in report.records if each.policy == label and each.condition == condition
        ]
        if len(records) != 1:
            raise ValueError(
                f"{label} has {len(records)} records on condition {condition}, not one"
            )
        (record,) = records
        directory = directories.get(record.experiment_id)
        if directory is None:
            raise ValueError(f"no directory given holds experiment {record.experiment_id!r}")
        made.append(
            _Traced(
                policy=label,
                record=directory / EPISODES / f"{record.episode}.json",
                experiment_id=record.experiment_id,
                episode=record.episode,
                condition=condition,
                digest=record.record_digest,
                authorisation=authorisation,
            )
        )
    return made


def write_traces(made: Sequence[_Traced], out: Path, *, jobs: int) -> list[Path]:
    """Runs each episode again, `jobs` at a time, each in a process of its
    own, and writes its trace to `out/<label>.json`."""
    out.mkdir(parents=True, exist_ok=True)
    context = multiprocessing.get_context("spawn")
    with ProcessPoolExecutor(max_workers=jobs, mp_context=context) as pool:
        written = []
        for trace in pool.map(_trace, made):
            path = out / f"{trace.policy}.json"
            path.write_text(trace.model_dump_json(indent=1) + "\n")
            written.append(path)
    return written


def chosen(traces: Sequence[AirTrace], policies: Sequence[str]) -> list[AirTrace]:
    """The traces of `policies`, refused for one not traced."""
    traced = {trace.policy: trace for trace in traces}
    missing = [policy for policy in policies if policy not in traced]
    if missing:
        raise ValueError(f"no trace of {missing}: traced are {sorted(traced)}")
    return [traced[policy] for policy in policies]


def read_traces(directory: Path) -> list[AirTrace]:
    return [
        AirTrace.model_validate_json(path.read_bytes()) for path in sorted(directory.glob("*.json"))
    ]


# -- what the figures read of the report ----------------------------------


@dataclass(frozen=True)
class Styled:
    """A policy as the figures draw it: its label, its name, whether it is
    a reference, and its colour."""

    label: str
    name: str
    reference: bool
    colour: str

    @property
    def caption(self) -> str:
        return f"{self.label}, {self.name}" if not self.reference else self.label


def styles(report: BenchmarkReport, highlight: Sequence[str]) -> dict[str, Styled]:
    """Each policy's style, in the report's order: a highlighted one's
    colour by its place in `highlight`, a matched one's grey, a
    reference's darker grey."""
    if len(highlight) > len(HIGHLIGHTS):
        raise ValueError(f"at most {len(HIGHLIGHTS)} policies are highlighted, not {highlight}")
    labels = [policy.label for policy in report.policies]
    unknown = [label for label in highlight if label not in labels]
    if unknown:
        raise ValueError(f"the report names no policy {unknown}")
    return {
        policy.label: Styled(
            label=policy.label,
            name=policy.identity.name,
            reference=policy.reference is not None,
            colour=_colour(policy, highlight),
        )
        for policy in report.policies
    }


def _colour(policy: PolicyReported, highlight: Sequence[str]) -> str:
    if policy.label in highlight:
        return HIGHLIGHTS[highlight.index(policy.label)]
    return MUTED if policy.information == Information.MATCHED else SECONDARY


def _number(value: MeasureValue, said: str) -> float:
    if isinstance(value, NotComparable):
        raise ValueError(f"{said} is not comparable: {value.not_comparable}")
    return value


def measure(report: BenchmarkReport, named: MeasureNamed) -> MeasureReported:
    """The report's measure, whole: not a part of it (a device, a status)."""
    found = [
        each
        for each in report.measures
        if (each.name, each.version, each.of) == (named.name, named.version, None)
    ]
    if len(found) != 1:
        raise ValueError(f"the report gives {named.name} v{named.version} {len(found)} times")
    return found[0]


def by_condition(reported: MeasureReported) -> dict[str, list[float]]:
    """Each policy's value of a measure on each condition, in the
    conditions' order: its seeds' mean."""
    return {
        values.policy: [
            _number(each.mean, f"{values.policy}'s {reported.name} on condition {each.condition}")
            for each in values.by_condition
        ]
        for values in reported.values
    }


def _agrees(drawn: float, reported: float, said: str) -> None:
    if not math.isclose(drawn, reported, rel_tol=AGREE, abs_tol=AGREE):
        raise ValueError(f"{said}: {drawn!r} drawn, {reported!r} in the report")


@dataclass(frozen=True)
class DifferenceDrawn:
    """A matched policy's difference from the comparator, and its mean's
    interval: none where the report gives none, as over one condition."""

    policy: str
    by_condition: tuple[float, ...]
    mean: float
    interval: tuple[float, float] | None


@dataclass(frozen=True)
class PricedDrawn:
    """What the priced figure draws: the measure, its unit, each policy's
    score on each condition at the stated prices, each matched policy's
    difference from the comparator, and each policy's mean at each scale
    of the penalty prices."""

    measure: str
    unit: str
    comparator: str
    by_condition: dict[str, list[float]]
    differences: dict[str, DifferenceDrawn]
    scales: tuple[float, ...]
    at_scales: dict[str, list[float]]


def _priced(report: BenchmarkReport) -> PricedRanking:
    if len(report.priced) != 1:
        raise ValueError(f"the report ranks {len(report.priced)} priced scores, not one")
    return report.priced[0]


def priced_drawn(report: BenchmarkReport) -> PricedDrawn:
    """The priced figure's values, read from the report, each mean checked
    against the report's ranking at the stated prices."""
    ranking = _priced(report)
    reported = measure(report, ranking.measure)
    values = by_condition(reported)
    scales = tuple(at.scale for at in ranking.policies[0].at)
    at_scales: dict[str, list[float]] = {}
    for policy in ranking.policies:
        if tuple(at.scale for at in policy.at) != scales:
            raise ValueError(f"{policy.policy} is ranked at other scales than {scales}")
        at_scales[policy.policy] = [
            _number(at.score, f"{policy.policy}'s priced score at ×{at.scale:g}")
            for at in policy.at
        ]
        _agrees(
            fmean(values[policy.policy]),
            at_scales[policy.policy][scales.index(STATED)],
            f"{policy.policy}'s mean {ranking.measure.name} at the stated prices",
        )
    differences = {}
    for difference in reported.differences:
        drawn = DifferenceDrawn(
            policy=difference.policy,
            by_condition=tuple(
                _number(each, f"{difference.policy}'s difference")
                for each in difference.by_condition
            ),
            mean=_number(difference.mean, f"{difference.policy}'s mean difference"),
            interval=difference.interval,
        )
        _agrees(fmean(drawn.by_condition), drawn.mean, f"{difference.policy}'s mean difference")
        differences[difference.policy] = drawn
    return PricedDrawn(
        measure=ranking.measure.name,
        unit=_currency(ranking),
        comparator=report.comparator,
        by_condition=values,
        differences=differences,
        scales=scales,
        at_scales=at_scales,
    )


def _currency(ranking: PricedRanking) -> str:
    """The priced score's unit, its currency named as the prices name it,
    when they all name one."""
    currencies = {price.unit.split()[0] for price in ranking.prices}
    if len(currencies) != 1:
        return ranking.unit
    return ranking.unit.replace(CURRENCY_WORD, currencies.pop())


@dataclass(frozen=True)
class TradeOffDrawn:
    """What the trade-off figure draws: each policy's heat given and hours
    outside its band on each condition, their means, and the matched
    policies on the front, by their heat."""

    heat_unit: str
    hours_unit: str
    heat: dict[str, list[float]]
    hours: dict[str, list[float]]
    means: dict[str, tuple[float, float]]
    front: tuple[str, ...]


def trade_off_drawn(report: BenchmarkReport) -> TradeOffDrawn:
    """The trade-off figure's values, read from the report's measures
    condition by condition, each mean checked against the report's point."""
    trade_off = report.trade_off
    if trade_off.heat is None or not trade_off.hours:
        raise ValueError(f"the report draws no trade-off: {trade_off.not_drawn}")
    heat_measure = measure(report, trade_off.heat)
    heat = by_condition(heat_measure)
    hours_measures = [measure(report, named) for named in trade_off.hours]
    each_hours = [by_condition(each) for each in hours_measures]
    hours = {
        policy: [
            math.fsum(parts) for parts in zip(*(each[policy] for each in each_hours), strict=True)
        ]
        for policy in heat
    }
    means = {}
    for point in trade_off.points:
        drawn = (fmean(heat[point.policy]), fmean(hours[point.policy]))
        _agrees(drawn[0], _number(point.heat, f"{point.policy}'s heat"), f"{point.policy}'s heat")
        _agrees(
            drawn[1],
            _number(point.hours_outside, f"{point.policy}'s hours"),
            f"{point.policy}'s hours outside",
        )
        means[point.policy] = drawn
    front = tuple(
        sorted(
            (point.policy for point in trade_off.points if point.on_front),
            key=lambda policy: means[policy][0],
        )
    )
    return TradeOffDrawn(
        heat_unit=heat_measure.unit,
        hours_unit=hours_measures[0].unit,
        heat=heat,
        hours=hours,
        means=means,
        front=front,
    )


@dataclass(frozen=True)
class Band:
    """A goal's band in the hours it holds: its bounds, and the intervals of
    the episode, in seconds from its start, that it is scored over."""

    goal_id: str
    low: float
    high: float
    intervals: tuple[Interval, ...]


def temperature_bands(benchmark: Benchmark) -> list[Band]:
    """The benchmark's air temperature goals with both bounds, each in the
    hours of the episode it holds in, after its warm-up, as its measures
    are scored (`evaluation.scoring`)."""
    episodes = benchmark.episodes
    bands = []
    for stated in benchmark.goals:
        goal = stated.goal
        if goal.unit != AIR_TEMPERATURE_UNIT or goal.low is None or goal.high is None:
            continue
        intervals = within_hours([(episodes.warm_up_s, episodes.end_s)], goal.hours)
        bands.append(Band(goal.goal_id, goal.low, goal.high, tuple(intervals)))
    return bands


def outside_band_measures(report: BenchmarkReport) -> dict[str, MeasureNamed]:
    """The measure of how far outside each constraint an episode goes, by
    the constraint's goal."""
    return {each.goal: each.measure for each in report.feasibility}


# -- each band's two sides --------------------------------------------------


class Sides(_Model):
    """How far a trace's air is outside a band: below its foot and above
    its top, in K·h and in hours, over the hours the band is scored in."""

    policy: str
    condition: int
    goal: str
    below_kh: float
    above_kh: float
    below_h: float
    above_h: float


def band_sides(
    report: BenchmarkReport, traces: Sequence[AirTrace], benchmarks: Sequence[Benchmark] = ()
) -> list[Sides]:
    """Each trace's two sides of each temperature band, on the report's
    benchmark, packaged or among `benchmarks`: see the module."""
    of_the_report(report, traces)
    benchmark = benchmark_named(report.benchmark, benchmarks)
    outside = outside_band_measures(report)
    found = []
    for trace in traces:
        samples = list(zip(trace.times_s, trace.air_temperature_c, strict=True))
        for band in temperature_bands(benchmark):
            named = outside.get(band.goal_id)
            if named is None:
                raise ValueError(f"the report scores no measure of band {band.goal_id!r}")
            below_kh = above_kh = below_s = above_s = 0.0
            for seconds, value in held(samples, band.intervals):
                if value < band.low:
                    below_kh += seconds * (band.low - value)
                    below_s += seconds
                elif value > band.high:
                    above_kh += seconds * (value - band.high)
                    above_s += seconds
            sides = Sides(
                policy=trace.policy,
                condition=trace.condition,
                goal=band.goal_id,
                below_kh=below_kh / HOUR_S,
                above_kh=above_kh / HOUR_S,
                below_h=below_s / HOUR_S,
                above_h=above_s / HOUR_S,
            )
            reported = by_condition(measure(report, named))[trace.policy][trace.condition]
            _agrees(
                sides.below_kh + sides.above_kh,
                reported,
                f"{trace.policy}'s {named.name} on condition {trace.condition}, below and above",
            )
            found.append(sides)
    return found


def sides_markdown(sides: Sequence[Sides]) -> str:
    """The sides as a reader reads them: each policy's means over its
    conditions, by band, then each condition's."""
    keys = sorted({(each.policy, each.goal) for each in sides})
    lines = [
        "| Policy | Band | Conditions | Below, K·h | Above, K·h | Below, h | Above, h |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for policy, goal in keys:
        mine = [each for each in sides if (each.policy, each.goal) == (policy, goal)]
        lines.append(
            f"| {policy} | {goal} | {len(mine)} | {fmean(e.below_kh for e in mine):.3g}"
            f" | {fmean(e.above_kh for e in mine):.3g} | {fmean(e.below_h for e in mine):.3g}"
            f" | {fmean(e.above_h for e in mine):.3g} |"
        )
    lines += [
        "",
        "| Policy | Band | Condition | Below, K·h | Above, K·h | Below, h | Above, h |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for each in sorted(sides, key=lambda e: (e.policy, e.goal, e.condition)):
        lines.append(
            f"| {each.policy} | {each.goal} | {each.condition} | {each.below_kh:.3g}"
            f" | {each.above_kh:.3g} | {each.below_h:.3g} | {each.above_h:.3g} |"
        )
    return "\n".join(lines) + "\n"


def write_sides(sides: Sequence[Sides], out: Path) -> list[Path]:
    out.mkdir(parents=True, exist_ok=True)
    as_json = out / "sides.json"
    as_json.write_text(
        json.dumps([each.model_dump(mode="json") for each in sides], indent=1) + "\n"
    )
    as_markdown = out / "sides.md"
    as_markdown.write_text(sides_markdown(sides))
    return [as_json, as_markdown]


# -- drawing ---------------------------------------------------------------


# The figures' text, axes and output, as matplotlib's settings.
STYLE: Final[dict[RcKeyType, Any]] = {
    "font.family": "DejaVu Sans",
    "font.size": FONT_PT,
    "axes.titlesize": FONT_PT,
    "axes.labelsize": FONT_PT,
    "axes.edgecolor": AXIS,
    "axes.labelcolor": INK,
    "axes.linewidth": THIN_PT,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "xtick.color": SECONDARY,
    "ytick.color": SECONDARY,
    "xtick.labelsize": SMALL_PT,
    "ytick.labelsize": SMALL_PT,
    "xtick.major.width": THIN_PT,
    "ytick.major.width": THIN_PT,
    "grid.color": GRID,
    "grid.linewidth": THIN_PT,
    "legend.fontsize": SMALL_PT,
    "legend.frameon": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    # Fonts embedded as TrueType, as journals ask, and the same
    # hatching and paths on every run.
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "svg.hashsalt": "greenhouse-open",
    "path.simplify": False,
}


def _save(figure: Figure, out: Path, name: str) -> list[Path]:
    """Writes the figure as PDF and PNG, with no date or software stamped
    in either, so that the same figure gives the same bytes."""
    out.mkdir(parents=True, exist_ok=True)
    pdf, png = out / f"{name}.pdf", out / f"{name}.png"
    figure.savefig(pdf, metadata={"CreationDate": None, "ModDate": None, "Producer": None})
    figure.savefig(png, dpi=PNG_DPI, metadata={"Software": None})
    plt.close(figure)
    return [pdf, png]


def _padded(low: float, high: float) -> tuple[float, float]:
    span = (high - low) or 1.0
    return low - PAD * span, high + PAD * span


def _order(styled: dict[str, Styled], labels: Sequence[str]) -> list[str]:
    """The labels in the report's order, matched policies before references."""
    ordered = [label for label in styled if label in labels]
    return [label for label in ordered if not styled[label].reference] + [
        label for label in ordered if styled[label].reference
    ]


def draw_priced(drawn: PricedDrawn, styled: dict[str, Styled], out: Path) -> list[Path]:
    """The priced figure: see the module."""
    figure, (scores, differences, scales) = plt.subplots(
        1,
        3,
        figsize=(WIDE_IN, PRICED_HEIGHT_IN),
        gridspec_kw={"width_ratios": (1.2, 0.9, 1.3), "wspace": 0.55},
    )
    figure.subplots_adjust(left=0.2, right=0.99, top=0.9, bottom=0.36)
    _draw_scores(scores, drawn, styled)
    not_drawn = _draw_differences(differences, drawn, styled)
    not_drawn += _draw_scales(scales, drawn, styled)
    for letter, axes in zip("abc", (scores, differences, scales), strict=True):
        axes.set_title(f"({letter})", loc="left", fontweight="bold", color=INK)
    conditions = len(next(iter(drawn.by_condition.values())))
    _footnote(
        figure,
        [
            f"Small marks: each of the {conditions} conditions; large: their mean."
            " In (b), the bar is the mean's 95 % interval."
            " Diamonds: the references, not ranked.",
            *not_drawn,
        ],
    )
    return _save(figure, out, "priced")


def _interval_said(interval: tuple[float, float] | None, *, figures: bool = False) -> str:
    if interval is None:
        return "no interval"
    low, high = interval
    return f"{_signed(low, figures=figures)} to {_signed(high, figures=figures)}"


def _draw_scores(axes: Axes, drawn: PricedDrawn, styled: dict[str, Styled]) -> None:
    labels = _order(styled, list(drawn.by_condition))
    positions = _rows(labels, styled)
    for label in labels:
        style, row = styled[label], positions[label]
        values = drawn.by_condition[label]
        _conditions(axes, values, [row] * len(values), style)
        mean = fmean(values)
        _mean(axes, mean, row, style)
        axes.annotate(
            _figure(mean),
            (max(values), row),
            xytext=(5, 0),
            textcoords="offset points",
            va="center",
            fontsize=SMALL_PT,
            color=SECONDARY,
        )
    every = [value for values in drawn.by_condition.values() for value in values]
    scale = _score_axis(axes, min(every), max(every))
    axes.set_yticks([positions[label] for label in labels])
    axes.set_yticklabels([styled[label].caption for label in labels])
    axes.invert_yaxis()
    axes.grid(axis="x")
    axes.set_axisbelow(True)
    axes.tick_params(axis="y", length=0)
    axes.set_xlabel(f"Priced score ({drawn.unit}{scale})")


def _score_axis(axes: Axes, low: float, high: float) -> str:
    """The scores' axis, with room for the means' values after the highest:
    a log one, when every score is above zero, as they span powers of ten;
    a linear one when a score is zero, which a log one has no place for.
    Gives what the axis's label says of its scale."""
    if low <= 0:
        left, right = _padded(low, high)
        axes.set_xlim(left, right + LINEAR_LABELS_ROOM * (right - left))
        return ""
    axes.set_xscale("log")
    axes.set_xlim(low / LOG_PAD, high * LOG_PAD**3)
    _plain_log_ticks(axes, low / LOG_PAD, high * LOG_PAD**3)
    return ", log scale"


def _rows(labels: Sequence[str], styled: dict[str, Styled]) -> dict[str, float]:
    """Each policy's row, the references set apart from the matched."""
    rows: dict[str, float] = {}
    row = 0.0
    for label, previous in zip(labels, [None, *labels[:-1]], strict=True):
        if previous is not None and styled[label].reference and not styled[previous].reference:
            row += REFERENCES_GAP
        rows[label] = row
        row += 1.0
    return rows


def _draw_differences(axes: Axes, drawn: PricedDrawn, styled: dict[str, Styled]) -> list[str]:
    """Draws the highlighted policies' differences; gives a line naming the
    others', with their intervals, if any."""
    ordered = _order(styled, list(drawn.differences))
    shown = [label for label in ordered if styled[label].colour in HIGHLIGHTS]
    for row, label in enumerate(shown):
        difference, style = drawn.differences[label], styled[label]
        _conditions(axes, difference.by_condition, [row] * len(difference.by_condition), style)
        if difference.interval is not None:
            low, high = difference.interval
            axes.plot([low, high], [row, row], color=style.colour, linewidth=2 * LINE_PT, zorder=3)
        _mean(axes, difference.mean, row, style)
        axes.annotate(
            f"{_signed(difference.mean)} ({_interval_said(difference.interval)})",
            (difference.mean, row),
            xytext=(0, 7),
            textcoords="offset points",
            ha="center",
            fontsize=SMALL_PT,
            color=SECONDARY,
        )
    axes.axvline(0.0, color=AXIS, linewidth=LINE_PT, zorder=1)
    axes.set_yticks(range(len(shown)))
    axes.set_yticklabels(shown)
    axes.set_ylim(len(shown) - 0.4, -0.7)
    axes.tick_params(axis="y", length=0)
    axes.grid(axis="x")
    axes.set_axisbelow(True)
    axes.set_xlabel(f"Difference from {drawn.comparator} ({drawn.unit})")
    left_out = [label for label in ordered if label not in shown]
    if not left_out:
        return []
    said = "; ".join(
        f"{label} {_signed(drawn.differences[label].mean, figures=True)}"
        f" ({_interval_said(drawn.differences[label].interval, figures=True)})"
        for label in left_out
    )
    return [f"Not drawn in (b), each its mean difference and interval: {said}."]


def _draw_scales(axes: Axes, drawn: PricedDrawn, styled: dict[str, Styled]) -> list[str]:
    """Draws the highlighted policies' and the references' means at each
    scale; gives a line naming the others', if any."""
    ordered = _order(styled, list(drawn.at_scales))
    shown = [
        label for label in ordered if styled[label].colour in HIGHLIGHTS or styled[label].reference
    ]
    places = list(range(len(drawn.scales)))
    ends = []
    for label in shown:
        style, values = styled[label], drawn.at_scales[label]
        axes.plot(
            places,
            values,
            color=style.colour,
            linewidth=LINE_PT,
            linestyle="--" if style.reference else "-",
            marker="D" if style.reference else "o",
            markersize=LINE_MARKER_PT,
            markerfacecolor="white" if style.reference else style.colour,
            markeredgecolor=style.colour,
            markeredgewidth=THIN_PT,
            zorder=2,
        )
        ends.append((label, float(places[-1]), values[-1]))
    axes.set_xticks(places)
    axes.set_xticklabels([f"×{scale:g}" for scale in drawn.scales])
    axes.set_xlim(-0.25, places[-1] + SCALE_LABELS_ROOM)
    axes.grid(axis="y")
    axes.set_axisbelow(True)
    axes.set_xlabel("Penalty prices, scaled")
    axes.set_ylabel(f"Mean priced score ({drawn.unit})")
    _place_labels(axes, ends, candidates=AT_LINE_END)
    left_out = [label for label in ordered if label not in shown]
    if not left_out:
        return []
    said = "; ".join(
        f"{label} {_figure(drawn.at_scales[label][0])} to {_figure(drawn.at_scales[label][-1])}"
        for label in left_out
    )
    return [f"Not drawn in (c), each from ×{drawn.scales[0]:g} to ×{drawn.scales[-1]:g}: {said}."]


def _conditions(axes: Axes, xs: Sequence[float], ys: Sequence[float], style: Styled) -> None:
    """A policy's value on each condition: a faint dot, a reference's a
    small hollow diamond."""
    if style.reference:
        axes.scatter(
            xs,
            ys,
            s=CONDITION_MARKER,
            marker="D",
            facecolors="none",
            edgecolors=style.colour,
            linewidths=THIN_PT,
            alpha=CONDITION_ALPHA,
            zorder=2,
        )
        return
    axes.scatter(
        xs,
        ys,
        s=CONDITION_MARKER,
        color=style.colour,
        alpha=CONDITION_ALPHA,
        linewidths=0,
        zorder=2,
    )


def _mean(axes: Axes, x: float, y: float, style: Styled) -> None:
    """A policy's mean: a dot ringed in white, a reference's a hollow
    diamond."""
    axes.scatter(
        [x],
        [y],
        s=MEAN_MARKER,
        marker="D" if style.reference else "o",
        facecolors="white" if style.reference else style.colour,
        edgecolors=style.colour if style.reference else "white",
        linewidths=LINE_PT if style.reference else THIN_PT,
        zorder=4,
    )


def _figure(value: float) -> str:
    """A value to three significant figures, its trailing zeros kept."""
    return f"{value:#.3g}".rstrip(".").replace("-", MINUS)


def _signed(value: float, *, figures: bool = False) -> str:
    """A difference with its sign: to two decimals, or to three significant
    figures."""
    said = _figure(abs(value)) if figures else f"{abs(value):.2f}"
    return f"{MINUS if value < 0 else '+'}{said}"


def _plain_log_ticks(axes: Axes, low: float, high: float) -> None:
    """A log axis's ticks at 1, 2 and 5 times each power of ten within its
    limits, written as plain numbers."""
    ticks = [
        step * 10.0**power
        for power in range(math.floor(math.log10(low)), math.ceil(math.log10(high)) + 1)
        for step in LOG_STEPS
        if low <= step * 10.0**power <= high
    ]
    axes.set_xticks(ticks)
    axes.set_xticklabels([f"{tick:g}" for tick in ticks])
    axes.minorticks_off()


def _footnote(figure: Figure, lines: Sequence[str]) -> None:
    """Lines under a figure's panels, at its left edge."""
    figure.text(
        FOOTNOTE_LEFT,
        FOOTNOTE_BOTTOM_IN / figure.get_figheight(),
        "\n".join(lines),
        fontsize=SMALL_PT,
        color=SECONDARY,
        va="bottom",
        ha="left",
        linespacing=1.5,
    )


def _place_labels(
    axes: Axes,
    points: Sequence[tuple[str, float, float]],
    *,
    candidates: Sequence[tuple[float, float, str, str]],
) -> None:
    """Names each point beside it, at the first of `candidates` (an offset
    in points and an alignment) where its name overlaps no other point's
    mark or name and stays within the axes; at the first, if none is
    clear. Called once the axes' limits and the figure's layout are set."""
    figure = axes.get_figure()
    assert isinstance(figure, Figure)
    renderer = figure.canvas.get_renderer()  # type: ignore[attr-defined]
    radius = math.sqrt(MEAN_MARKER) / 2 * figure.dpi / POINTS_PER_INCH
    taken = []
    for _, x, y in points:
        at_x, at_y = axes.transData.transform((x, y))
        taken.append(Bbox.from_extents(at_x - radius, at_y - radius, at_x + radius, at_y + radius))
    for label, x, y in points:
        chosen = None
        for dx, dy, horizontal, vertical in candidates:
            text = axes.annotate(
                label,
                (x, y),
                xytext=(dx, dy),
                textcoords="offset points",
                ha=horizontal,
                va=vertical,
                fontsize=SMALL_PT,
                color=INK,
                zorder=5,
            )
            box = text.get_window_extent(renderer)
            inside = axes.bbox.contains(box.x0, box.y0) and axes.bbox.contains(box.x1, box.y1)
            if inside and not any(box.overlaps(other) for other in taken):
                chosen = text
                taken.append(box)
                break
            text.remove()
        if chosen is None:
            dx, dy, horizontal, vertical = candidates[0]
            axes.annotate(
                label,
                (x, y),
                xytext=(dx, dy),
                textcoords="offset points",
                ha=horizontal,
                va=vertical,
                fontsize=SMALL_PT,
                color=INK,
                zorder=5,
            )


def draw_trade_off(drawn: TradeOffDrawn, styled: dict[str, Styled], out: Path) -> list[Path]:
    """The trade-off figure: see the module."""
    figure, axes = plt.subplots(figsize=(NARROW_IN, TRADE_OFF_HEIGHT_IN))
    figure.subplots_adjust(left=0.15, right=0.97, top=0.97, bottom=0.25)
    front = [drawn.means[label] for label in drawn.front]
    steps_x, steps_y = _staircase(front)
    axes.plot(steps_x, steps_y, color=AXIS, linewidth=LINE_PT, linestyle=":", zorder=1)
    ordered = _order(styled, list(drawn.means))
    for label in ordered:
        style = styled[label]
        _conditions(axes, drawn.heat[label], drawn.hours[label], style)
        heat, hours = drawn.means[label]
        _mean(axes, heat, hours, style)
    axes.grid(True)
    axes.set_axisbelow(True)
    axes.set_xlabel(f"Heat given ({drawn.heat_unit})")
    axes.set_ylabel(f"Hours outside the band, day and night ({drawn.hours_unit})")
    most_heat = max(max(each) for each in drawn.heat.values())
    most_hours = max(max(each) for each in drawn.hours.values())
    axes.set_xlim(-PAD * most_heat, (1 + PAD) * most_heat)
    axes.set_ylim(0.0, (1 + PAD) * most_hours)
    _place_labels(
        axes,
        [(label, *drawn.means[label]) for label in ordered],
        candidates=BESIDE_A_POINT,
    )
    conditions = len(next(iter(drawn.heat.values())))
    figure.legend(
        handles=[
            Line2D(
                [],
                [],
                color=MUTED,
                marker="o",
                linestyle="",
                markersize=5,
                markeredgecolor="white",
                label="a matched policy's mean",
            ),
            Line2D(
                [],
                [],
                color=SECONDARY,
                marker="D",
                linestyle="",
                markersize=4.5,
                markerfacecolor="white",
                label="a reference's, not ranked",
            ),
            Line2D(
                [],
                [],
                color=MUTED,
                marker="o",
                linestyle="",
                markersize=2.5,
                alpha=CONDITION_ALPHA,
                markeredgewidth=0,
                label=f"each of the {conditions} conditions",
            ),
            Line2D(
                [],
                [],
                color=AXIS,
                linestyle=":",
                linewidth=LINE_PT,
                label="no matched policy beats it on both",
            ),
        ],
        loc="lower left",
        bbox_to_anchor=(FOOTNOTE_LEFT, 0.0),
        ncol=2,
        handlelength=1.6,
        columnspacing=1.0,
    )
    return _save(figure, out, "trade_off")


def _staircase(points: Sequence[tuple[float, float]]) -> tuple[list[float], list[float]]:
    """The front's points, by increasing heat, joined by steps: each down
    from the last point's hours to the next's at the next's heat."""
    xs: list[float] = []
    ys: list[float] = []
    for heat, hours in points:
        if ys:
            xs.append(heat)
            ys.append(ys[-1])
        xs.append(heat)
        ys.append(hours)
    return xs, ys


def of_the_report(report: BenchmarkReport, traces: Sequence[AirTrace]) -> None:
    """Refuses a trace that is not of an episode the report gives: one of
    another run, or of another of its experiments, kept in the same
    directory."""
    recorded = {
        (each.policy, each.condition, each.experiment_id, each.episode, each.record_digest)
        for each in report.records
    }
    for trace in traces:
        key = (
            trace.policy,
            trace.condition,
            trace.experiment_id,
            trace.episode,
            trace.record_digest,
        )
        if key not in recorded:
            raise ValueError(
                f"{trace.policy}'s trace, of episode {trace.episode} of {trace.experiment_id!r}"
                f" on condition {trace.condition} with record digest {trace.record_digest},"
                " is not of a record the report gives"
            )


def draw_air(
    traces: Sequence[AirTrace],
    report: BenchmarkReport,
    styled: dict[str, Styled],
    out: Path,
    *,
    benchmarks: Sequence[Benchmark] = (),
) -> list[Path]:
    """The air figure, on the report's benchmark, packaged or among
    `benchmarks`: see the module."""
    conditions = {trace.condition for trace in traces}
    if len(conditions) != 1:
        raise ValueError(f"the traces are on conditions {sorted(conditions)}, not one")
    of_the_report(report, traces)
    benchmark = benchmark_named(report.benchmark, benchmarks)
    bands = temperature_bands(benchmark)
    outside = outside_band_measures(report)
    ordered = sorted(traces, key=lambda trace: list(styled).index(trace.policy))
    figure, panels = plt.subplots(
        len(ordered),
        1,
        sharex=True,
        sharey=True,
        squeeze=False,
        figsize=(WIDE_IN, AIR_PANEL_HEIGHT_IN * len(ordered) + AIR_EXTRA_HEIGHT_IN),
    )
    low = min(min(min(t.air_temperature_c), min(t.outside_temperature_c)) for t in ordered)
    high = max(max(max(t.air_temperature_c), max(t.outside_temperature_c)) for t in ordered)
    low = min(low, *(band.low for band in bands))
    high = max(high, *(band.high for band in bands))
    end_days = benchmark.episodes.end_s / DAY_S
    for axes, trace in zip(panels[:, 0], ordered, strict=True):
        style = styled[trace.policy]
        axes.axvspan(0.0, benchmark.episodes.warm_up_s / DAY_S, color=WARM_UP, linewidth=0)
        for band, fill in zip(bands, (DAY_BAND, NIGHT_BAND), strict=False):
            for start, end in band.intervals:
                axes.fill_between(
                    [start / DAY_S, end / DAY_S],
                    band.low,
                    band.high,
                    color=fill,
                    linewidth=0,
                    zorder=0,
                )
        days = [moment / DAY_S for moment in trace.times_s]
        axes.plot(days, trace.outside_temperature_c, color=MUTED, linewidth=THIN_PT, zorder=1)
        axes.plot(
            days,
            trace.air_temperature_c,
            color=style.colour if style.colour in HIGHLIGHTS else INK,
            linewidth=AIR_LINE_PT,
            zorder=2,
        )
        axes.set_title(style.caption, loc="left", fontweight="bold", color=INK, pad=3)
        axes.set_title(
            _outside_said(report, outside, bands, trace),
            loc="right",
            fontsize=SMALL_PT,
            color=SECONDARY,
            pad=3,
        )
        axes.set_ylim(*_padded(low, high))
        axes.yaxis.set_major_locator(MultipleLocator(AIR_TICK_C))
        axes.set_xlim(0.0, end_days)
        axes.grid(axis="y")
        axes.set_axisbelow(True)
    last = panels[-1, 0]
    last.set_xticks(range(math.floor(end_days) + 1))
    last.set_xlabel(f"Day of the episode, condition {ordered[0].condition}")
    figure.supylabel(f"Air temperature ({AIR_TEMPERATURE_UNIT})", fontsize=FONT_PT, color=INK)
    _air_legend(figure, bands)
    figure.subplots_adjust(
        left=0.07,
        right=0.99,
        top=1 - 0.35 / figure.get_figheight(),
        bottom=0.45 / figure.get_figheight(),
        hspace=0.3,
    )
    return _save(figure, out, "air")


def _outside_said(
    report: BenchmarkReport,
    outside: dict[str, MeasureNamed],
    bands: Sequence[Band],
    trace: AirTrace,
) -> str:
    """How far outside each band the policy's air went on the condition, as
    the report gives it."""
    said = []
    for band in bands:
        named = outside.get(band.goal_id)
        if named is None:
            continue
        reported = measure(report, named)
        value = by_condition(reported)[trace.policy][trace.condition]
        said.append(f"{band.goal_id}: {_figure(value)} {reported.unit}")
    return "Outside " + "; ".join(said) if said else ""


def _air_legend(figure: Figure, bands: Sequence[Band]) -> None:
    handles = [
        Line2D([], [], color=INK, linewidth=LINE_PT, label="house air"),
        Line2D([], [], color=MUTED, linewidth=THIN_PT, label="outside air"),
        *(
            Patch(color=fill, label=f"{band.goal_id}, {band.low:g} to {band.high:g} °C")
            for band, fill in zip(bands, (DAY_BAND, NIGHT_BAND), strict=False)
        ),
        Patch(color=WARM_UP, label="warm-up, not scored"),
    ]
    figure.legend(
        handles=handles,
        loc="upper center",
        ncol=len(handles),
        bbox_to_anchor=(0.5, 1.0),
        handlelength=1.8,
    )


def draw(
    report: BenchmarkReport,
    *,
    traces: Sequence[AirTrace],
    highlight: Sequence[str],
    out: Path,
    benchmarks: Sequence[Benchmark] = (),
) -> list[Path]:
    """Every figure the report and the traces give, the air's on the
    report's benchmark, packaged or among `benchmarks`: see the module."""
    styled = styles(report, highlight)
    with mpl.rc_context(STYLE):
        written = draw_priced(priced_drawn(report), styled, out)
        written += draw_trade_off(trade_off_drawn(report), styled, out)
        if traces:
            written += draw_air(traces, report, styled, out, benchmarks=benchmarks)
    return written


# -- the commands ------------------------------------------------------------


def _read_report(path: Path) -> BenchmarkReport:
    return BenchmarkReport.model_validate_json(path.read_bytes())


def main(argv: Sequence[str] | None = None, *, said: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m research.benchmarks.figures",
        description="A benchmark run's figures, from its report and its records.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    traces = commands.add_parser("traces", help="run episodes again and keep their house air")
    traces.add_argument("report", type=Path, help="the report's report.json")
    traces.add_argument("results", type=Path, nargs="+", help="the experiments' directories")
    traces.add_argument("--condition", type=int, required=True)
    traces.add_argument("--policies", nargs="+", required=True, help="the policies' labels")
    traces.add_argument("--authorisation", type=Path, required=True)
    traces.add_argument("--jobs", type=int, default=1)
    traces.add_argument("--out", type=Path, required=True)
    figures = commands.add_parser("draw", help="draw the figures")
    figures.add_argument("report", type=Path, help="the report's report.json")
    figures.add_argument("--traces", type=Path, help="the traces' directory, for the air figure")
    figures.add_argument("--highlight", nargs="*", default=(), help="up to three policies' labels")
    figures.add_argument(
        "--air", nargs="+", help="the traced policies the air figure shows, by default every one"
    )
    figures.add_argument(
        "--benchmark", type=Path, help="the benchmark's file, if the report's is not packaged"
    )
    figures.add_argument("--out", type=Path, required=True)
    split = commands.add_parser("sides", help="each band's air below its foot and above its top")
    split.add_argument("report", type=Path, help="the report's report.json")
    split.add_argument("traces", type=Path, nargs="+", help="the traces' directories")
    split.add_argument(
        "--benchmark", type=Path, help="the benchmark's file, if the report's is not packaged"
    )
    split.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    report = _read_report(args.report)
    if args.command == "traces":
        made = traced(
            report,
            args.results,
            condition=args.condition,
            policies=args.policies,
            authorisation=args.authorisation,
        )
        for path in write_traces(made, args.out, jobs=args.jobs):
            said(str(path))
        return 0
    if args.command == "sides":
        benchmarks = () if args.benchmark is None else (read_benchmark(args.benchmark.read_text()),)
        read = [trace for directory in args.traces for trace in read_traces(directory)]
        for path in write_sides(band_sides(report, read, benchmarks), args.out):
            said(str(path))
        return 0
    found = read_traces(args.traces) if args.traces is not None else []
    if args.air is not None:
        found = chosen(found, args.air)
    given = () if args.benchmark is None else (read_benchmark(args.benchmark.read_text()),)
    for path in draw(
        report, traces=found, highlight=args.highlight, out=args.out, benchmarks=given
    ):
        said(str(path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
