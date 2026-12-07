"""A benchmark run's figures (`research.benchmarks.figures`): what they
read of the report, the bands they draw, the records they run again, and
the same bytes for the same inputs."""

import json
import shutil
from datetime import date
from pathlib import Path
from statistics import fmean

import matplotlib.pyplot as plt
import pytest
from greenhouse_protocol.benchmark import (
    Information,
    MeasureClass,
    MeasureNamed,
    MeasureRole,
    NotComparable,
    Price,
    PriceSource,
)
from greenhouse_protocol.contracts.policy import PolicyIdentity
from greenhouse_sim.core.clock import DAY_S
from greenhouse_sim.evaluation.report import (
    BenchmarkReport,
    ConstraintFeasibility,
    Difference,
    MeasureReported,
    OnCondition,
    PolicyPriced,
    PolicyReported,
    PolicyValues,
    PricedAt,
    PricedRanking,
    RecordReported,
    TradeOff,
    TradeOffPoint,
)

from greenhouse_sim.benchmarks import packaged_benchmark
from research.benchmarks import figures

HELD_OUT = Path(__file__).resolve().parents[1] / "research/benchmarks/climate_spring_v1/held_out"
BENCHMARK = packaged_benchmark("climate-spring", 1)
HOUR_S = 3600.0
DIGEST = "0" * 64
PRICED = MeasureNamed(name="priced-score", version=1)
HEAT = MeasureNamed(name="heat-given", version=1)
BY_DAY = MeasureNamed(name="hours-temperature-outside-band-by-day", version=1)
BY_NIGHT = MeasureNamed(name="hours-temperature-outside-band-by-night", version=1)
OUTSIDE_BY_DAY = MeasureNamed(name="temperature-outside-band-by-day", version=1)
OUTSIDE_BY_NIGHT = MeasureNamed(name="temperature-outside-band-by-night", version=1)
# Each policy's value of each measure on two conditions.
SCORES = {"P0": [10.0, 12.0], "P1": [1.5, 1.3], "P2": [1.4, 1.6], "loops": [1.0, 1.1]}
HEATS = {"P0": [0.0, 0.0], "P1": [30.0, 34.0], "P2": [40.0, 38.0], "loops": [36.0, 37.0]}
DAYS = {"P0": [50.0, 60.0], "P1": [4.0, 6.0], "P2": [2.0, 1.0], "loops": [0.5, 0.0]}
NIGHTS = {"P0": [40.0, 44.0], "P1": [10.0, 12.0], "P2": [3.0, 2.0], "loops": [1.0, 1.0]}
OUTSIDE = {"P0": [90.0, 95.0], "P1": [7.0, 9.0], "P2": [1.0, 2.0], "loops": [0.2, 0.0]}
SCALES = (0.5, 1.0, 2.0)
SOURCE = PriceSource(citation="These tests", date=date(2026, 1, 1))


def _policy(label: str, place: int, reference: str | None = None) -> PolicyReported:
    return PolicyReported(
        label=label,
        experiment_id="climate_spring_held_out" if reference is None else "loops_experiment",
        policy=place,
        reference=reference,
        information=Information.MATCHED if reference is None else Information.PRIVILEGED,
        identity=PolicyIdentity(name=f"policy_{place}", version="1"),
        factory="example:Policy",
        settings_sha256=DIGEST,
        seeds=(None,),
    )


def _measure(
    named: MeasureNamed,
    unit: str,
    values: dict[str, list[float]],
    *,
    comparator: str | None = None,
) -> MeasureReported:
    differences: tuple[Difference, ...] = ()
    if comparator is not None:
        differences = tuple(
            Difference(
                policy=policy,
                by_condition=tuple(
                    value - against for value, against in zip(each, values[comparator], strict=True)
                ),
                mean=fmean(each) - fmean(values[comparator]),
                interval=(fmean(each) - fmean(values[comparator]) - 0.1, 0.5),
                conditions=len(each),
            )
            for policy, each in values.items()
            if policy not in {comparator, "loops"}
        )
    return MeasureReported(
        name=named.name,
        version=named.version,
        digest=DIGEST,
        of=None,
        unit=unit,
        measure_class=MeasureClass.CLIMATE,
        role=MeasureRole.COMPARED,
        values=tuple(
            PolicyValues(
                policy=policy,
                by_condition=tuple(
                    OnCondition(
                        condition=condition,
                        seeds=(value,),
                        mean=value,
                        sd=None,
                        low=None,
                        high=None,
                    )
                    for condition, value in enumerate(each)
                ),
                mean=fmean(each),
            )
            for policy, each in values.items()
        ),
        differences=differences,
    )


def _ranking(scores: dict[str, list[float]]) -> PricedRanking:
    """The ranking of each policy's mean of `scores`, at each scale."""
    return PricedRanking(
        measure=PRICED,
        unit="currency m⁻²",
        prices=(
            Price(
                price_id="heat",
                value=0.025,
                unit="EUR MJ⁻¹",
                description="A made-up price of heat",
                source=SOURCE,
            ),
            Price(
                price_id="day",
                value=0.03,
                unit="EUR m⁻² (K·h)⁻¹",
                description="A made-up penalty",
                convention=True,
                source=SOURCE,
            ),
        ),
        penalties=("day",),
        policies=tuple(
            PolicyPriced(
                policy=policy,
                at=tuple(
                    PricedAt(
                        scale=scale,
                        score=fmean(each) * (0.8 + 0.2 * scale),
                        rank=None if policy == "loops" else 1,
                    )
                    for scale in SCALES
                ),
            )
            for policy, each in scores.items()
        ),
        moved=(),
    )


def _report(**changed: object) -> BenchmarkReport:
    """A report of three matched policies and a reference on two
    conditions, with what the figures read of it; built field by field,
    as a whole report holds far more."""
    trade_off = TradeOff(
        heat=HEAT,
        hours=(BY_DAY, BY_NIGHT),
        points=tuple(
            TradeOffPoint(
                policy=policy,
                heat=fmean(HEATS[policy]),
                hours_outside=fmean(DAYS[policy]) + fmean(NIGHTS[policy]),
                on_front=None if policy == "loops" else policy != "P1",
            )
            for policy in SCORES
        ),
        not_drawn=None,
    )
    fields: dict[str, object] = {
        "benchmark": BENCHMARK.named,
        "comparator": "P1",
        "policies": (
            _policy("P0", 0),
            _policy("P1", 1),
            _policy("P2", 2),
            _policy("loops", 0, reference="loops"),
        ),
        "measures": (
            _measure(PRICED, "currency m⁻²", SCORES, comparator="P1"),
            _measure(HEAT, "MJ m⁻²", HEATS),
            _measure(BY_DAY, "h", DAYS),
            _measure(BY_NIGHT, "h", NIGHTS),
            _measure(OUTSIDE_BY_DAY, "K·h", OUTSIDE),
            _measure(OUTSIDE_BY_NIGHT, "K·h", OUTSIDE),
        ),
        "priced": (_ranking(SCORES),),
        "trade_off": trade_off,
        "feasibility": (
            ConstraintFeasibility(
                goal="air-temperature-by-day",
                measure=OUTSIDE_BY_DAY,
                tolerance=6.0,
                unit="K·h",
                policies=(),
            ),
            ConstraintFeasibility(
                goal="air-temperature-by-night",
                measure=OUTSIDE_BY_NIGHT,
                tolerance=6.0,
                unit="K·h",
                policies=(),
            ),
        ),
        "records": (),
    }
    fields.update(changed)
    return BenchmarkReport.model_construct(**fields)  # type: ignore[arg-type]


def _trace(policy: str, episode: int = 0) -> figures.AirTrace:
    times = tuple(hour * HOUR_S for hour in range(7 * 24 + 1))
    return figures.AirTrace(
        policy=policy,
        experiment_id="climate_spring_held_out",
        episode=episode,
        condition=0,
        record_digest=DIGEST,
        times_s=times,
        air_temperature_c=tuple(18.0 + (moment % DAY_S) / DAY_S * 6.0 for moment in times),
        air_relative_humidity_pct=tuple(80.0 for _ in times),
        outside_temperature_c=tuple(8.0 + (moment % DAY_S) / DAY_S * 4.0 for moment in times),
    )


def _recorded_as(trace: figures.AirTrace) -> RecordReported:
    """The report's record of the episode a trace is of."""
    return RecordReported(
        experiment_id=trace.experiment_id,
        episode=trace.episode,
        policy=trace.policy,
        condition=trace.condition,
        seed=None,
        record_digest=trace.record_digest,
    )


def _traced_report(traces: list[figures.AirTrace], **changed: object) -> BenchmarkReport:
    """A report giving the records the traces are of."""
    return _report(records=tuple(_recorded_as(trace) for trace in traces), **changed)


def test_the_priced_figure_reads_the_reports_values() -> None:
    drawn = figures.priced_drawn(_report())

    assert drawn.by_condition == SCORES
    assert drawn.comparator == "P1"
    # The currency the prices name, in place of the measure's word for it.
    assert drawn.unit == "EUR m⁻²"
    assert drawn.scales == SCALES
    assert drawn.at_scales["P2"][1] == pytest.approx(fmean(SCORES["P2"]))
    assert drawn.differences["P2"].by_condition == pytest.approx((-0.1, 0.3))
    assert set(drawn.differences) == {"P0", "P2"}


def test_a_mean_not_the_reports_is_refused() -> None:
    report = _report()
    ranking = report.priced[0]
    wrong = ranking.model_copy(
        update={
            "policies": (
                PolicyPriced(
                    policy="P2",
                    at=tuple(PricedAt(scale=scale, score=9.0, rank=1) for scale in SCALES),
                ),
            )
        }
    )

    with pytest.raises(ValueError, match="P2's mean priced-score at the stated prices"):
        figures.priced_drawn(_report(priced=(wrong,)))


def test_a_value_not_comparable_is_refused() -> None:
    report = _report()
    measure = report.measures[0]
    values = measure.values[0]
    first = values.by_condition[0].model_copy(
        update={"mean": NotComparable(not_comparable="no prices")}
    )
    broken = measure.model_copy(
        update={
            "values": (
                values.model_copy(update={"by_condition": (first, *values.by_condition[1:])}),
                *measure.values[1:],
            )
        }
    )

    with pytest.raises(ValueError, match="not comparable: no prices"):
        figures.priced_drawn(_report(measures=(broken, *report.measures[1:])))


def test_the_trade_off_sums_the_hours_by_day_and_by_night() -> None:
    drawn = figures.trade_off_drawn(_report())

    assert drawn.heat == HEATS
    assert drawn.hours["P1"] == [14.0, 18.0]
    assert drawn.means["P2"] == (39.0, 4.0)
    # The matched policies on the front, by their heat; the reference never.
    assert drawn.front == ("P0", "P2")


def test_the_bands_hold_in_their_hours_after_the_warm_up() -> None:
    by_day, by_night = figures.temperature_bands(BENCHMARK)

    assert (by_day.goal_id, by_day.low, by_day.high) == ("air-temperature-by-day", 18.0, 26.0)
    assert by_day.intervals[0] == (DAY_S + 7 * HOUR_S, DAY_S + 19 * HOUR_S)
    assert len(by_day.intervals) == 6
    assert (by_night.low, by_night.high) == (15.0, 20.0)
    # The first night is scored from the warm-up's end; each after it runs
    # from 19 h to 7 h, across midnight.
    assert by_night.intervals[:2] == (
        (DAY_S, DAY_S + 7 * HOUR_S),
        (DAY_S + 19 * HOUR_S, 2 * DAY_S + 7 * HOUR_S),
    )


def test_at_most_three_policies_are_highlighted() -> None:
    with pytest.raises(ValueError, match="at most 3"):
        figures.styles(_report(), ["P0", "P1", "P2", "loops"])
    with pytest.raises(ValueError, match="names no policy"):
        figures.styles(_report(), ["P9"])

    styled = figures.styles(_report(), ["P2", "P1"])

    assert styled["P2"].colour == figures.HIGHLIGHTS[0]
    assert styled["P1"].colour == figures.HIGHLIGHTS[1]
    assert styled["P0"].colour == figures.MUTED
    assert styled["loops"].reference


def test_the_figures_are_the_same_bytes_each_time(tmp_path: Path) -> None:
    traces = [_trace("P2"), _trace("loops", episode=1)]
    report = _traced_report(traces)

    first = figures.draw(report, traces=traces, highlight=["P1", "P2"], out=tmp_path / "first")
    again = figures.draw(report, traces=traces, highlight=["P1", "P2"], out=tmp_path / "again")

    assert [path.name for path in first] == [
        "priced.pdf",
        "priced.png",
        "trade_off.pdf",
        "trade_off.png",
        "air.pdf",
        "air.png",
    ]
    for one, other in zip(first, again, strict=True):
        assert one.read_bytes() == other.read_bytes(), one.name


def test_the_air_figure_takes_one_condition(tmp_path: Path) -> None:
    other = _trace("loops").model_copy(update={"condition": 1})

    with pytest.raises(ValueError, match="not one"):
        figures.draw(_report(), traces=[_trace("P2"), other], highlight=[], out=tmp_path)


def test_a_trace_not_of_a_record_the_report_gives_is_refused(tmp_path: Path) -> None:
    traces = [_trace("P2"), _trace("loops", episode=1)]
    report = _traced_report(traces)
    earlier = traces[0].model_copy(update={"record_digest": "1" * 64})
    other_episode = traces[0].model_copy(update={"episode": 5})

    for stale in (earlier, other_episode):
        with pytest.raises(ValueError, match="is not of a record the report gives"):
            figures.draw(report, traces=[stale, traces[1]], highlight=[], out=tmp_path)
    assert not (tmp_path / "air.pdf").exists()


def _difference_without_interval(measure: MeasureReported) -> MeasureReported:
    return measure.model_copy(
        update={
            "differences": tuple(
                each.model_copy(update={"interval": None}) for each in measure.differences
            )
        }
    )


def test_a_difference_the_report_gives_no_interval_is_drawn_without_one(tmp_path: Path) -> None:
    report = _report()
    priced, *others = report.measures
    without = _report(measures=(_difference_without_interval(priced), *others))

    drawn = figures.priced_drawn(without)

    assert drawn.differences["P2"].interval is None
    assert drawn.differences["P2"].mean == pytest.approx(0.1)
    # P2's drawn in (b) without its bar; P0's named under the figure.
    written = figures.draw(without, traces=[], highlight=["P2"], out=tmp_path)
    assert [path.name for path in written][:2] == ["priced.pdf", "priced.png"]


def test_a_zero_priced_score_is_drawn_on_a_linear_axis(tmp_path: Path) -> None:
    scores = {**SCORES, "loops": [0.0, 1.1]}
    report = _report()
    _, *others = report.measures
    with_zero = _report(
        measures=(_measure(PRICED, "currency m⁻²", scores, comparator="P1"), *others),
        priced=(_ranking(scores),),
    )

    written = figures.draw(with_zero, traces=[], highlight=["P2"], out=tmp_path)

    assert (tmp_path / "priced.pdf") in written
    figure, axes = plt.subplots()
    assert figures._score_axis(axes, 0.0, 12.0) == ""
    assert axes.get_xscale() == "linear"
    assert axes.get_xlim()[0] < 0.0
    assert figures._score_axis(axes, 1.0, 12.0) == ", log scale"
    assert axes.get_xscale() == "log"
    plt.close(figure)


# A version of the benchmark not packaged: the same file, its version moved.
UNPACKAGED = BENCHMARK.model_copy(update={"version": 2})


def test_the_air_figure_reads_a_benchmark_not_packaged(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    traces = [_trace("P2"), _trace("loops", episode=1)]
    report = _traced_report(traces, benchmark=UNPACKAGED.named)

    with pytest.raises(ValueError, match="no benchmark 'climate-spring' at version 2"):
        figures.draw(report, traces=traces, highlight=[], out=tmp_path / "packaged")
    written = figures.draw(
        report, traces=traces, highlight=[], out=tmp_path / "given", benchmarks=[UNPACKAGED]
    )
    assert tmp_path / "given" / "air.pdf" in written

    # And from the command, the benchmark's file given.
    benchmark = tmp_path / "benchmark.json"
    benchmark.write_text(UNPACKAGED.model_dump_json(indent=2))
    directory = tmp_path / "traces"
    directory.mkdir()
    for trace in traces:
        (directory / f"{trace.policy}.json").write_text(trace.model_dump_json())
    monkeypatch.setattr(figures, "_read_report", lambda _: report)
    said: list[str] = []
    given = ["draw", "report.json", "--traces", str(directory), "--out", str(tmp_path / "cli")]

    assert figures.main([*given, "--benchmark", str(benchmark)], said=said.append) == 0
    assert str(tmp_path / "cli" / "air.png") in said


def _results(tmp_path: Path) -> Path:
    """A directory holding the held-out run's matched experiment's file."""
    directory = tmp_path / "matched"
    directory.mkdir()
    shutil.copy(HELD_OUT / "matched.json", directory / "experiment.json")
    return directory


def _recorded(policy: str, episode: int, condition: int) -> RecordReported:
    return RecordReported(
        experiment_id="climate_spring_held_out",
        episode=episode,
        policy=policy,
        condition=condition,
        seed=None,
        record_digest=DIGEST,
    )


def test_each_traced_policys_record_is_the_one_the_report_gives(tmp_path: Path) -> None:
    results = _results(tmp_path)
    report = _report(records=(_recorded("P2", 10, 0), _recorded("P2", 11, 1)))

    (made,) = figures.traced(
        report,
        [results],
        condition=1,
        policies=["P2"],
        authorisation=HELD_OUT / "authorisation.json",
    )

    assert made.record == results / "episodes" / "11.json"
    assert (made.policy, made.episode, made.condition, made.digest) == ("P2", 11, 1, DIGEST)


def test_a_policy_with_no_one_record_on_the_condition_is_refused(tmp_path: Path) -> None:
    results = _results(tmp_path)
    twice = _report(records=(_recorded("P2", 10, 0), _recorded("P2", 11, 0)))
    authorisation = HELD_OUT / "authorisation.json"

    with pytest.raises(ValueError, match="2 records on condition 0"):
        figures.traced(twice, [results], condition=0, policies=["P2"], authorisation=authorisation)
    with pytest.raises(ValueError, match="names no policy 'P7'"):
        figures.traced(twice, [results], condition=0, policies=["P7"], authorisation=authorisation)
    elsewhere = _report(records=(_recorded("P2", 10, 0).model_copy(update={"experiment_id": "x"}),))
    with pytest.raises(ValueError, match="holds experiment 'x'"):
        figures.traced(
            elsewhere, [results], condition=0, policies=["P2"], authorisation=authorisation
        )


def test_the_air_figure_shows_the_traces_chosen() -> None:
    traces = [_trace("P2"), _trace("loops"), _trace("P0")]

    assert [each.policy for each in figures.chosen(traces, ["P0", "P2"])] == ["P0", "P2"]
    with pytest.raises(ValueError, match="no trace of \\['P1'\\]"):
        figures.chosen(traces, ["P1"])


# The night's warm side in `_trace`'s air, which climbs from 18 °C at
# midnight by 0.25 K an hour: from 19 h to midnight, 22.75 °C to 23.75 °C,
# held an hour each, above the night band's top of 20 °C by 16.25 K·h, on
# each of the six days after the warm-up; within the day's band, and the
# night's after midnight.
NIGHTS_ABOVE_KH = 6 * (2.75 + 3.0 + 3.25 + 3.5 + 3.75)
NIGHTS_ABOVE_H = 6 * 5.0


def _sided_report(trace: figures.AirTrace, night_kh: float) -> BenchmarkReport:
    """A report giving the trace's record, its band measures `night_kh` by
    night and none by day on the trace's condition."""
    measures = tuple(
        _measure(OUTSIDE_BY_NIGHT, "K·h", {trace.policy: [night_kh, 0.0]})
        if each.name == OUTSIDE_BY_NIGHT.name
        else _measure(OUTSIDE_BY_DAY, "K·h", {trace.policy: [0.0, 0.0]})
        if each.name == OUTSIDE_BY_DAY.name
        else each
        for each in _report().measures
    )
    return _traced_report([trace], measures=measures)


def test_a_bands_two_sides_are_its_air_below_the_foot_and_above_the_top() -> None:
    trace = _trace("P2")
    sides = figures.band_sides(_sided_report(trace, NIGHTS_ABOVE_KH), [trace])
    by_goal = {each.goal: each for each in sides}
    assert set(by_goal) == {"air-temperature-by-day", "air-temperature-by-night"}
    night = by_goal["air-temperature-by-night"]
    assert (night.below_kh, night.below_h) == (0.0, 0.0)
    assert night.above_kh == pytest.approx(NIGHTS_ABOVE_KH, abs=1e-9)
    assert night.above_h == pytest.approx(NIGHTS_ABOVE_H, abs=1e-9)
    day = by_goal["air-temperature-by-day"]
    assert (day.below_kh, day.above_kh, day.below_h, day.above_h) == (0.0, 0.0, 0.0, 0.0)


def test_two_sides_that_do_not_add_to_the_reports_value_are_refused() -> None:
    trace = _trace("P2")
    with pytest.raises(ValueError, match="below and above"):
        figures.band_sides(_sided_report(trace, NIGHTS_ABOVE_KH + 1.0), [trace])


def test_the_sides_are_written_as_json_and_as_a_table(tmp_path: Path) -> None:
    trace = _trace("P2")
    sides = figures.band_sides(_sided_report(trace, NIGHTS_ABOVE_KH), [trace])
    paths = figures.write_sides(sides, tmp_path)
    assert [path.name for path in paths] == ["sides.json", "sides.md"]
    read = [figures.Sides.model_validate(each) for each in json.loads(paths[0].read_text())]
    assert read == sides
    assert "| P2 | air-temperature-by-night | 1 | 0 | 97.5 | 0 | 30 |" in paths[1].read_text()
