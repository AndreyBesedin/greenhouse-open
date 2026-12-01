"""An episode's scores (P25.3, decisions 0081 and 0082): each measure's
value for one episode, from its record and from the run it carried out,
read once its policy has stopped.

- **A record's measure** is worked out from the episode's record as it was
  written (`measuring.record_values`): its actions by status, its
  decisions skipped and their times.
- **An instrument's measure** is worked out from the series the
  evaluator's instruments read of the run as carried out
  (`instruments.Instruments`, `measuring.series_value`): one value, or one
  for each device.
- **On a benchmark** (P25.4), an episode is scored on the benchmark's
  measures, and its scores name the benchmark by name, version and digest.
  A measure's window is the episode after the benchmark's warm-up where its
  definition says so; a measure against a goal is scored against the
  benchmark's goal, over the hours of the day the goal holds in
  (`measuring.within_hours`); and the priced score weighs the measures it
  names at the benchmark's prices (`measuring.priced_value`).
- **On no benchmark,** an episode is scored on every definition the
  protocol packages, at each of its versions, and its scores name no
  benchmark. Its window is the whole episode, since no warm-up is stated. A
  measure against a goal's bounds, whose goal is a benchmark's, and the
  priced score, whose prices are a benchmark's, are not comparable, and say
  so.
- Either way, the harvest of a crop grown by area, which the instrument
  does not count, is not comparable, and says so.

Scores are a record of their own (`greenhouse_protocol.benchmark.
EpisodeScores`), beside the episode's and never inside its digest: the
record's digest, each value's measure by name, version and digest, and the
evaluator's software. The same record, the same run carried out and the
same definitions give the same scores.
"""

from collections.abc import Mapping, Sequence
from typing import Final

from greenhouse_protocol.benchmark import (
    Benchmark,
    EpisodeScores,
    FromInstrument,
    FromMeasures,
    FromRecord,
    Instrument,
    MeasureDefinition,
    MeasureNamed,
    MeasureScored,
    MeasureValue,
    MeasureWindow,
    NotComparable,
    packaged_measure,
    packaged_measures,
    scored,
)
from greenhouse_protocol.context import Goal
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.measuring import (
    Interval,
    priced_value,
    record_values,
    series_value,
    within_hours,
)

from greenhouse_sim.evaluation.instruments import Instruments
from greenhouse_sim.services.runs import RunRequest
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.services.system import software

# Why a measure has no value on no benchmark, or for a crop grown by area.
NO_PRICES: Final = NotComparable(
    not_comparable="its prices are a benchmark's, and the episode is scored on none"
)
HARVEST_NOT_COUNTED: Final = NotComparable(
    not_comparable="its crop is grown by area, whose harvest the instrument does not count"
)


def score_episode(
    simulator: Simulator,
    record: EpisodeRecord,
    run: RunRequest,
    measures: Sequence[MeasureDefinition] | None = None,
    *,
    benchmark: Benchmark | None = None,
) -> EpisodeScores:
    """An episode's scores: from `record`, as it was written, and `run`, the
    run it carried out (`experiment.carry_out_episode`), from its start to
    the episode's end. On `benchmark`, by its measures; on none, by
    `measures`, every packaged definition unless given. See the module.
    Refused as the instruments refuse a run, and beyond its end."""
    end_s = record.run.episode_end_s
    instruments = Instruments(simulator, run, end_s)
    if benchmark is None:
        definitions = packaged_measures() if measures is None else measures
        whole: list[Interval] = [(0.0, end_s)]
        return EpisodeScores(
            record_digest=record.digest,
            benchmark=None,
            measures=tuple(
                value
                for definition in definitions
                for value in _values(definition, record, instruments, whole)
            ),
            software=software(),
        )
    if measures is not None:
        raise ValueError("an episode on a benchmark is scored on the benchmark's measures alone")
    definitions = [
        packaged_measure(named.measure.name, named.measure.version) for named in benchmark.measures
    ]
    # Every measure but a priced one first, as a priced one weighs them.
    values: dict[MeasureNamed, list[MeasureScored]] = {}
    for definition in definitions:
        if isinstance(definition.source, FromMeasures):
            continue
        goal = None
        if definition.goal is not None:
            stated = benchmark.goal(definition.goal)
            assert stated is not None  # a benchmark's refusals say it states it
            goal = stated.goal
        window = _window(definition, end_s, benchmark.episodes.warm_up_s, goal)
        values[definition.named] = _values(definition, record, instruments, window, goal)
    weighed = {
        named: scores[0].value
        for named, scores in values.items()
        if len(scores) == 1 and scores[0].of is None
    }
    for definition in definitions:
        if isinstance(definition.source, FromMeasures):
            price = priced_value(definition, weighed, benchmark.price_values())
            values[definition.named] = [scored(definition, price)]
    return EpisodeScores(
        record_digest=record.digest,
        benchmark=benchmark.named,
        measures=tuple(value for definition in definitions for value in values[definition.named]),
        software=software(),
    )


def _window(
    definition: MeasureDefinition, end_s: float, warm_up_s: float, goal: Goal | None
) -> list[Interval]:
    """A measure's window on a benchmark: the episode, or the episode after
    its warm-up, narrowed to its goal's hours if it is scored against one."""
    start_s = warm_up_s if definition.window == MeasureWindow.AFTER_WARM_UP else 0.0
    return within_hours([(start_s, end_s)], None if goal is None else goal.hours)


def _values(
    definition: MeasureDefinition,
    record: EpisodeRecord,
    instruments: Instruments,
    window: Sequence[Interval],
    goal: Goal | None = None,
) -> list[MeasureScored]:
    """A measure's values for one episode: one, or one for each part it is
    broken down by. A measure against a goal is scored against `goal`, its
    benchmark's, or is not comparable on none; a priced score is not
    comparable here, on no benchmark."""
    given: Mapping[str | None, MeasureValue]
    match definition.source:
        case FromRecord():
            given = record_values(definition, record)
        case FromMeasures():
            given = {None: NO_PRICES}
        case FromInstrument() if definition.goal is not None and goal is None:
            given = {
                None: NotComparable(
                    not_comparable=f"its goal {definition.goal!r} is a benchmark's,"
                    " and the episode is scored on none"
                )
            }
        case FromInstrument(instrument=Instrument.HARVEST) if not instruments.harvest_counted:
            given = {None: HARVEST_NOT_COUNTED}
        case FromInstrument() as source:
            given = {
                of: series_value(
                    definition, samples, window, goal=goal, floor_area_m2=instruments.floor_m2
                )
                for of, samples in instruments.series(source).items()
            }
    return [scored(definition, value, of=of) for of, value in given.items()]
