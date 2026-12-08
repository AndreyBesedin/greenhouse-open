"""A benchmark's report (P25.10), from experiments' directories made here
of made-up records and scores: paired differences whose interval holds a
known difference, a stochastic policy's seeds averaged, feasibility by
tolerance, the trade-off's front, the priced ranking at half and double
the penalty prices, the harvest and the references apart, values not
comparable shown and never averaged, the directories refused when they
disagree, and the command writing the same bytes each time."""

import hashlib
import json
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from math import sqrt
from pathlib import Path
from typing import Any, Final

import pytest
from greenhouse_protocol import experiment as records
from greenhouse_protocol.benchmark import (
    Benchmark,
    BenchmarkNamed,
    EpisodeScores,
    FromMeasures,
    MeasureRole,
    MeasureValue,
    NotComparable,
    packaged_measure,
    scored,
)
from greenhouse_protocol.budget import OBSERVATIONS_ONLY, InformationBudget
from greenhouse_protocol.contracts.policy import PolicyIdentity
from greenhouse_protocol.measuring import priced_value
from greenhouse_protocol.plan import Principal, PrincipalKind

from greenhouse_sim.evaluation.__main__ import main
from greenhouse_sim.evaluation.report import (
    BenchmarkReport,
    MeasureReported,
    PolicyValues,
    benchmark_report,
)
from greenhouse_sim.evaluation.report_markdown import REPORT_JSON, REPORT_MARKDOWN, markdown
from greenhouse_sim.experiment.paired import Experiment

DAY_S: Final = 86_400.0
END_S: Final = 7 * DAY_S
DAY: Final = {"from_s": 25_200.0, "to_s": 68_400.0}
NIGHT: Final = {"from_s": 68_400.0, "to_s": 25_200.0}
PRINCIPAL: Final = Principal(kind=PrincipalKind.POLICY, id="climate_policy")
SOFTWARE: Final = records.Software(
    producer="greenhouse-sim",
    producer_version="0.9.0",
    protocol_version="0.9.0",
    python="3.14.0",
    commit=None,
)
SOURCE: Final = {"citation": "the benchmark's own statement", "date": "2026-12-01"}
# The heat's price, in EUR per MJ, and each penalty's, per unit-hour.
HEAT_PRICE: Final = 0.012
PENALTY: Final = 0.05
TUNING: Final = [{"seed": seed} for seed in (1, 2, 3, 4)]
HELD_OUT: Final = [{"seed": 101}, {"seed": 102}]
PRICED: Final = "priced-score"
# The measures compared: the priced score's own, and the hours outside the
# band the trade-off reads.
COMPARED: Final = (
    "heat-given",
    "temperature-outside-band-by-day",
    "temperature-outside-band-by-night",
    "hours-temperature-outside-band-by-day",
    "hours-temperature-outside-band-by-night",
    "humidity-above-limit",
    PRICED,
)
LOOPS: Final = "controller_loops"
# A measure by device: one value each.
SWITCHES: Final = "device-switches"


def _constraint(
    goal_id: str, bounds: tuple[float | None, float], hours: object, tolerance: float
) -> dict[str, Any]:
    goal = {
        "goal_id": goal_id,
        "description": f"The air within its bounds: {goal_id}.",
        "unit": "°C",
        "sense": "within",
        "low": bounds[0],
        "high": bounds[1],
        "hours": hours,
    }
    return {"goal": goal, "tolerance": tolerance}


def _penalty(price_id: str) -> dict[str, Any]:
    return {
        "price_id": price_id,
        "value": PENALTY,
        "unit": "EUR m⁻² per unit-hour",
        "description": "A penalty.",
        "convention": True,
        "source": SOURCE,
    }


BENCHMARK: Final = Benchmark.model_validate(
    {
        "name": "climate-spring",
        "version": 2,
        "benchmark_class": "climate",
        "description": "The house's air through a spring week.",
        "scenario": {
            "scenario_id": "benchmark_greenhouse",
            "layout": "default",
            "models": [{"part": "house_air", "model": "grid", "version": 1}],
        },
        "conditions": {"tuning": TUNING, "held_out": HELD_OUT},
        "episodes": {
            "end_s": END_S,
            "warm_up_s": DAY_S,
            "observations_every_s": 60.0,
            "cadence": {"least_s": 60.0, "most_s": 3600.0},
            "compute_budget_s": 10.0,
            "budget": OBSERVATIONS_ONLY.model_dump(mode="json"),
        },
        "principal": PRINCIPAL.model_dump(mode="json"),
        "grants": [{"kinds": ["set_level"]}],
        "goals": [
            _constraint("air-temperature-by-day", (18.0, 26.0), DAY, 4.5),
            _constraint("air-temperature-by-night", (15.0, 22.0), NIGHT, 8.0),
            _constraint("air-humidity", (None, 90.0), None, 5.0),
        ],
        "prices": [
            {
                "price_id": "heat",
                "value": HEAT_PRICE,
                "unit": "EUR MJ⁻¹",
                "description": "Heat from natural gas.",
                "source": {"citation": "a gas price", "date": "2026-11-01"},
            },
            _penalty("temperature-by-day-penalty"),
            _penalty("temperature-by-night-penalty"),
            _penalty("humidity-penalty"),
        ],
        "measures": [
            *(
                {"measure": {"name": name, "version": 1}, "role": "compared"}
                for name in (*COMPARED, SWITCHES)
            ),
            {"measure": {"name": "harvest", "version": 1}, "role": "reported"},
        ],
        "references": [
            {
                "reference_id": LOOPS,
                "information": "privileged",
                "description": "The house's own controller, reading its true air.",
                "scenario": {
                    "scenario_id": "benchmark_greenhouse_loops",
                    "layout": "default",
                    "models": [{"part": "house_air", "model": "grid", "version": 1}],
                },
            }
        ],
    }
)

# An episode's made-up values, by measure, or by measure and part as
# `measure/part`, the priced score worked out from them as its evaluator
# would.
type Made = dict[str, MeasureValue]
type Values = Callable[[int, int, int | None], Made]
# A deviation of the thermostat's lead on each condition, summing to none.
DEVIATION: Final = (0.2, -0.2, 0.1, -0.1)
LEAD_MJ: Final = 3.0
# Each matched policy's identity, by its place.
PORTFOLIO: Final = ("nothing", "conventional", "thermostat", "wasteful")


def _made(
    heat: float, day: float, night: float, hours: tuple[float, float], harvest: float
) -> Made:
    return {
        "heat-given": heat,
        "temperature-outside-band-by-day": day,
        "temperature-outside-band-by-night": night,
        "hours-temperature-outside-band-by-day": hours[0],
        "hours-temperature-outside-band-by-night": hours[1],
        "humidity-above-limit": 0.0,
        "harvest": harvest,
        f"{SWITCHES}/heater": heat / 10,
        f"{SWITCHES}/vents": 4.0,
    }


def portfolio(policy: int, condition: int, seed: int | None) -> Made:
    """Nothing on (P0): no heat, long outside its band. The conventional
    controller (P1), the comparator: more heat on each condition after the
    first. The thermostat (P2), at seeds 1 and 2: 3 MJ m⁻² more than the
    conventional's on average, its seeds half a unit either side; at seed 2
    on the last condition, 6 K·h outside its band by day, beyond its
    tolerance. The wasteful (P3): more heat and longer outside than the
    conventional."""
    colder = 5.0 * condition
    match policy:
        case 0:
            return _made(0.0, 15.0, 25.0, (15.0, 25.0), 800.0)
        case 1:
            return _made(100.0 + colder, 4.0, 6.0, (4.0, 6.0), 1000.0)
        case 2:
            spread = 0.5 if seed == 1 else -0.5
            heat = 100.0 + colder + LEAD_MJ + DEVIATION[condition] + spread
            day = 6.0 if (seed, condition) == (2, 3) else 3.0
            return _made(heat, day, 5.0, (3.0, 5.0), 1010.0)
        case _:
            return _made(120.0 + colder, 5.0, 7.0, (5.0, 7.0), 990.0)


def loops(policy: int, condition: int, seed: int | None) -> Made:
    """The privileged reference: less heat, and less time outside, than any;
    its house has no vents of the policies' to switch."""
    made = _made(90.0 + 5.0 * condition, 1.0, 1.0, (1.0, 1.0), 1100.0)
    return {key: value for key, value in made.items() if key != f"{SWITCHES}/vents"}


def _digest(text: str) -> str:
    return hashlib.sha256(text.encode()).hexdigest()


def _record(
    experiment: Experiment,
    number: int,
    place: records.EpisodePlace,
    entry: Any,
    name: str,
    *,
    software: records.Software,
) -> records.EpisodeRecord:
    condition = experiment.conditions[place.condition]
    made = records.PolicyEntry.model_validate(entry.model_dump())
    return records.EpisodeRecord(
        place=place,
        run=records.EpisodeRun(
            scenario_id=experiment.scenario_id,
            greenhouse_id="benchmark_greenhouse",
            layout="default",
            scenario_file_digest=None,
            run_id=f"{experiment.scenario_id}-{number}",
            epoch=0,
            condition=condition,
            seed=condition.seed or 0,
            start=datetime(2025, 3, 1, tzinfo=UTC),
            duration_s=END_S,
            episode_end_s=END_S,
            models=(),
            weather=records.WeatherSeries(every_s=600.0, sha256=_digest("weather")),
        ),
        policy=records.EpisodePolicy(
            identity=PolicyIdentity(name=name, version="1"),
            made=records.PolicyMade(entry=made, settings_sha256=records.settings_sha256({})),
            principal=PRINCIPAL,
            decide_every_s=600.0,
            plan_id="policy",
            budget=OBSERVATIONS_ONLY,
            compute_budget_s=None,
        ),
        software=software,
        trace=(),
        outcomes=(),
        digest=_digest(f"{experiment.experiment_id}/{number}"),
    )


def _scores(
    record: records.EpisodeRecord,
    made: Made,
    on: BenchmarkNamed | None,
    software: records.Software,
) -> EpisodeScores:
    values = dict(made)
    priced = packaged_measure(PRICED, 1)
    assert isinstance(priced.source, FromMeasures)
    if on is None:
        # Scored on no benchmark, as today: a constraint's measures and the
        # priced score have no goal or price.
        for name in COMPARED[1:]:
            values[name] = NotComparable(not_comparable="its goal is a benchmark's")
    else:
        weighed = {term.measure: values[term.measure.name] for term in priced.source.terms}
        values[PRICED] = priced_value(priced, weighed, BENCHMARK.price_values())
    return EpisodeScores(
        record_digest=record.digest,
        benchmark=on,
        measures=tuple(
            scored(packaged_measure(name, 1), value, of=of or None)
            for (name, _, of), value in (
                (key.partition("/"), value) for key, value in values.items()
            )
        ),
        software=software,
    )


def write_experiment(
    out: Path,
    values: Values,
    *,
    names: Sequence[str] = PORTFOLIO,
    seeds: Sequence[Sequence[int]] = ((), (), (1, 2), ()),
    scenario_id: str = "benchmark_greenhouse",
    conditions: Sequence[dict[str, int]] = TUNING,
    on: BenchmarkNamed | None = BENCHMARK.named,
    later: dict[str, Any] | None = None,
    software: records.Software = SOFTWARE,
) -> Path:
    """An experiment's directory as the runner writes it, of made-up
    records and scores, run and scored by `software`; `later`, the fields a
    later experiment's file adds."""
    fields = {
        "experiment_id": out.name,
        "scenario_id": scenario_id,
        "principal": PRINCIPAL.model_dump(mode="json"),
        "end_s": END_S,
        "conditions": list(conditions),
        "policies": [
            {"factory": f"baselines.{name}:make", "seeds": list(seeds[at])}
            for at, name in enumerate(names)
        ],
    }
    experiment = Experiment.model_validate(fields)
    (out / "episodes").mkdir(parents=True)
    (out / "scores").mkdir()
    (out / "experiment.json").write_text(json.dumps({**fields, **(later or {})}))
    for number, (place, episode) in enumerate(experiment.episodes()):
        record = _record(
            experiment, number, place, episode.policy, names[place.policy], software=software
        )
        (out / "episodes" / f"{number}.json").write_text(record.model_dump_json())
        assert record.policy.made is not None
        made = values(place.policy, place.condition, record.policy.made.entry.seed)
        scores = _scores(record, made, on, software)
        (out / "scores" / f"{number}.json").write_text(scores.model_dump_json())
    return out


def write_loops(out: Path, **changed: Any) -> Path:
    """The privileged reference's experiment: one policy that keeps
    everything, on the house with its controller's loops."""
    given = {"names": ("keep",), "seeds": ((),), "scenario_id": "benchmark_greenhouse_loops"}
    return write_experiment(out, loops, **(given | changed))


def _report(matched: Path, loops_dir: Path | None = None, **given: Any) -> BenchmarkReport:
    directories = [matched] if loops_dir is None else [matched, loops_dir]
    references = {} if loops_dir is None else {loops_dir: LOOPS}
    return benchmark_report(
        given.pop("benchmark", BENCHMARK),
        directories,
        comparator=given.pop("comparator", 1),
        references=given.pop("references", references),
        **given,
    )


@pytest.fixture(scope="module")
def directories(tmp_path_factory: pytest.TempPathFactory) -> tuple[Path, Path]:
    made = tmp_path_factory.mktemp("experiments")
    return write_experiment(made / "portfolio", portfolio), write_loops(made / "loops")


@pytest.fixture(scope="module")
def report(directories: tuple[Path, Path]) -> BenchmarkReport:
    return _report(*directories)


def _measure(report: BenchmarkReport, name: str, of: str | None = None) -> MeasureReported:
    return next(m for m in report.measures if (m.name, m.of) == (name, of))


def _values(measure: MeasureReported, policy: str) -> PolicyValues:
    return next(values for values in measure.values if values.policy == policy)


def test_the_interval_over_conditions_holds_a_known_difference(report: BenchmarkReport) -> None:
    heat = _measure(report, "heat-given")
    thermostat = next(d for d in heat.differences if d.policy == "P2")

    # Paired by condition, each condition's cold taken out: the lead and
    # its deviation, the seeds' spread averaged out.
    assert thermostat.by_condition == pytest.approx([LEAD_MJ + d for d in DEVIATION])
    assert thermostat.mean == pytest.approx(LEAD_MJ)
    assert thermostat.interval is not None
    low, high = thermostat.interval
    assert low < LEAD_MJ < high and low > 0
    assert thermostat.conditions == len(TUNING)
    # Nothing on, against the conventional controller: all of its heat.
    nothing = next(d for d in heat.differences if d.policy == "P0")
    assert nothing.by_condition == pytest.approx([-100.0, -105.0, -110.0, -115.0])
    assert nothing.interval is not None and nothing.interval[1] < 0
    # The comparator, and the reference, are paired with nothing.
    assert [d.policy for d in heat.differences] == ["P0", "P2", "P3"]
    assert report.bootstrap.model_dump() == {"resamples": 10_000, "seed": 0, "confidence": 0.95}


def test_a_stochastic_policys_seeds_are_averaged_and_their_spread_reported(
    report: BenchmarkReport,
) -> None:
    first = _values(_measure(report, "heat-given"), "P2").by_condition[0]

    assert first.seeds == pytest.approx([103.7, 102.7])
    assert first.mean == pytest.approx(103.2)
    assert first.sd == pytest.approx(1 / sqrt(2))
    assert (first.low, first.high) == pytest.approx((102.7, 103.7))
    # A policy at no seed has one value, and no spread.
    conventional = _values(_measure(report, "heat-given"), "P1").by_condition[0]
    assert (conventional.seeds, conventional.sd) == ((100.0,), None)
    assert "103.2 ± 0.7071" in markdown(report)


def test_infeasible_episodes_are_reported_and_not_dropped(report: BenchmarkReport) -> None:
    by_day = next(c for c in report.feasibility if c.goal == "air-temperature-by-day")
    met = {p.policy: (p.met, len(p.not_met), p.not_comparable) for p in by_day.policies}

    assert by_day.tolerance == 4.5 and by_day.unit == "K·h"
    assert met == {
        "P0": (0, 4, 0),
        "P1": (4, 0, 0),
        "P2": (7, 1, 0),
        "P3": (0, 4, 0),
        LOOPS: (4, 0, 0),
    }
    thermostat = next(p for p in by_day.policies if p.policy == "P2")
    # Condition 3's episodes are 15 to 19: P0, P1, P2 at seeds 1 and 2, P3.
    assert thermostat.not_met[0].model_dump() == {
        "experiment_id": "portfolio",
        "episode": 18,
        "condition": 3,
        "seed": 2,
        "value": 6.0,
    }
    # Still in every other table: its 6 K·h is in its mean on that condition.
    day = _values(_measure(report, "temperature-outside-band-by-day"), "P2")
    assert day.by_condition[3].mean == 4.5
    assert {c.goal for c in report.feasibility} == {
        "air-temperature-by-day",
        "air-temperature-by-night",
        "air-humidity",
    }
    assert "- P2: episode 18 of `portfolio` (condition 3, seed 2), 6 K·h" in markdown(report)


def test_a_policy_beaten_on_both_is_not_marked_on_the_trade_off(report: BenchmarkReport) -> None:
    trade_off = report.trade_off
    points = {p.policy: (p.heat, p.hours_outside, p.on_front) for p in trade_off.points}

    assert trade_off.heat is not None and trade_off.heat.name == "heat-given"
    assert [h.name for h in trade_off.hours] == [
        "hours-temperature-outside-band-by-day",
        "hours-temperature-outside-band-by-night",
    ]
    # The wasteful policy gives more heat than the conventional controller and
    # is longer outside its band: beaten on both.
    assert points["P3"] == pytest.approx((127.5, 12.0, False))
    assert points["P1"] == pytest.approx((107.5, 10.0, True))
    assert points["P0"][2] is True and points["P2"][2] is True
    # The reference beats them all, and is not compared: it moves no one
    # off the front.
    assert points[LOOPS][:2] == pytest.approx((97.5, 2.0))
    assert points[LOOPS][2] is None


def test_a_ranking_that_turns_on_the_penalty_prices_shows_it(report: BenchmarkReport) -> None:
    (priced,) = report.priced
    scores = {p.policy: {at.scale: at.score for at in p.at} for p in priced.policies}
    ranked = {
        scale: {p.policy: at.rank for p in priced.policies for at in p.at if at.scale == scale}
        for scale in (0.5, 1.0, 2.0)
    }

    assert priced.penalties == (
        "temperature-by-day-penalty",
        "temperature-by-night-penalty",
        "humidity-penalty",
    )
    # Its heat at 0.012 a MJ, its integrals at 0.05 a K·h, as stated; at
    # half and double, the penalties alone move.
    assert scores["P0"] == pytest.approx({0.5: 1.0, 1.0: 2.0, 2.0: 4.0})
    assert scores["P1"] == pytest.approx({0.5: 1.54, 1.0: 1.79, 2.0: 2.29})
    # The thermostat's day: 3 K·h, and 4.5 on the last condition.
    assert scores["P2"][1.0] == pytest.approx(110.5 * HEAT_PRICE + (3.375 + 5.0) * PENALTY)
    assert ranked[1.0] == {"P0": 3, "P1": 2, "P2": 1, "P3": 4, LOOPS: None}
    assert ranked[0.5] == {"P0": 1, "P1": 3, "P2": 2, "P3": 4, LOOPS: None}
    assert ranked[2.0] == {"P0": 4, "P1": 2, "P2": 1, "P3": 3, LOOPS: None}
    assert [(m.scale, m.policy, m.stated, m.rank) for m in priced.moved] == [
        (0.5, "P0", 3, 1),
        (0.5, "P1", 2, 3),
        (0.5, "P2", 1, 2),
        (2.0, "P0", 3, 4),
        (2.0, "P3", 4, 3),
    ]
    # At the stated prices, the score the evaluator gave.
    assert _values(_measure(report, PRICED), "P1").mean == pytest.approx(scores["P1"][1.0])
    text = markdown(report)
    assert "The ranking turns on the penalty prices:" in text
    assert "- ×0.5: P0 ranks 1, 3 at the stated prices" in text
    assert "not a loss a greenhouse measured" in text


def test_a_ranking_that_does_not_turn_on_the_penalty_prices_says_so(tmp_path: Path) -> None:
    two = write_experiment(
        tmp_path / "two",
        lambda policy, condition, seed: portfolio(2 * policy + 1, condition, seed),
        names=("conventional", "wasteful"),
        seeds=((), ()),
    )

    made = _report(two, comparator=0)

    assert made.priced[0].moved == ()
    assert "The ranking is the same at half, the stated and double penalty prices." in markdown(
        made
    )


def test_a_measure_by_device_is_reported_device_by_device(report: BenchmarkReport) -> None:
    heater = _measure(report, SWITCHES, "heater")

    assert _values(heater, "P1").mean == pytest.approx(10.75)
    assert next(d for d in heater.differences if d.policy == "P2").mean == pytest.approx(0.3)
    # A part one experiment's episodes give no value of is shown not comparable.
    vents = _values(_measure(report, SWITCHES, "vents"), LOOPS)
    assert vents.by_condition[0].mean == NotComparable(
        not_comparable="episode 0 gives no value of 'device-switches' for 'vents'"
    )
    assert vents.mean == NotComparable(not_comparable="not comparable on condition 0, 1, 2, 3")
    assert "### `device-switches` v1, of `heater` (switches d⁻¹)" in markdown(report)


def test_the_harvest_is_reported_as_a_prediction_never_compared(report: BenchmarkReport) -> None:
    harvest = _measure(report, "harvest")

    assert harvest.role == MeasureRole.REPORTED and harvest.differences == ()
    assert _values(harvest, "P2").mean == 1010.0
    assert all(at.measure.name == PRICED for at in report.priced)
    text = markdown(report)
    predictions = text.index("## Predictions, never compared")
    assert text.index("### `harvest` v1 (g m⁻²): the crop model's prediction") > predictions
    assert "### `harvest`" not in text[:predictions]


def test_a_reference_is_shown_beside_the_matched_policies_never_ranked_with_them(
    report: BenchmarkReport,
) -> None:
    reference = next(p for p in report.policies if p.label == LOOPS)

    assert (reference.reference, reference.information) == (LOOPS, "privileged")
    assert [r.reference_id for r in report.references] == [LOOPS]
    assert all(d.policy != LOOPS for m in report.measures for d in m.differences)
    assert _values(_measure(report, "heat-given"), LOOPS).mean == pytest.approx(97.5)
    assert "| controller_loops (privileged) |" in markdown(report)


def test_the_report_names_the_benchmark_and_every_records_digest(
    report: BenchmarkReport, directories: tuple[Path, Path]
) -> None:
    text = markdown(report)
    digests = [
        json.loads(path.read_text())["digest"]
        for directory in directories
        for path in sorted((directory / "episodes").glob("*.json"))
    ]

    assert report.benchmark == BENCHMARK.named and report.scored_on == BENCHMARK.named
    assert f"`climate-spring` version 2, SHA-256 `{BENCHMARK.digest}`" in text
    assert sorted(r.record_digest for r in report.records) == sorted(digests)
    assert len(digests) == 24 and all(digest in text for digest in digests)
    for directory, experiment in zip(directories, report.experiments, strict=True):
        written = (directory / "experiment.json").read_bytes()
        assert experiment.experiment_sha256 == hashlib.sha256(written).hexdigest()
        assert experiment.ran_with == experiment.scored_with == (SOFTWARE,)
    assert "greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.0, commit none" in text
    assert "The runner records no wall time for an experiment" in text
    assert not report.held_out and "4 of the benchmark's tuning conditions" in text


def test_a_value_not_comparable_is_shown_and_never_averaged(tmp_path: Path) -> None:
    unread = NotComparable(not_comparable="the heat meter was not read")

    def one_unread(policy: int, condition: int, seed: int | None) -> Made:
        made = portfolio(policy, condition, seed)
        return {**made, "heat-given": unread} if (policy, condition, seed) == (2, 2, 1) else made

    made = _report(write_experiment(tmp_path / "portfolio", one_unread))

    thermostat = _values(_measure(made, "heat-given"), "P2")
    assert thermostat.by_condition[2].seeds[0] == unread
    assert thermostat.by_condition[2].mean == unread and thermostat.by_condition[2].sd is None
    assert thermostat.by_condition[1].mean == pytest.approx(107.8)
    assert thermostat.mean == NotComparable(not_comparable="not comparable on condition 2")
    difference = next(d for d in _measure(made, "heat-given").differences if d.policy == "P2")
    assert difference.by_condition[2] == unread
    assert (difference.mean, difference.interval) == (
        NotComparable(not_comparable="not comparable on condition 2"),
        None,
    )
    # Nor placed on the trade-off, nor ranked.
    assert next(p for p in made.trade_off.points if p.policy == "P2").on_front is None
    priced = next(p for p in made.priced[0].policies if p.policy == "P2")
    assert all(at.rank is None and isinstance(at.score, NotComparable) for at in priced.at)
    assert "n/c, not comparable: the heat meter was not read" in markdown(made)


def test_directories_written_before_a_benchmark_was_named_are_reported(tmp_path: Path) -> None:
    """Today's scores name no benchmark: a constraint's measures and the
    priced score are not comparable, and shown so."""
    matched = write_experiment(tmp_path / "portfolio", portfolio, on=None)
    reference = write_loops(tmp_path / "loops", on=None)

    made = _report(matched, reference)

    assert made.scored_on is None
    assert "each episode on no benchmark" in markdown(made)
    assert all(
        (p.met, p.not_met, p.not_comparable) == (0, (), 8 if p.policy == "P2" else 4)
        for constraint in made.feasibility
        for p in constraint.policies
    )
    assert all(point.on_front is None for point in made.trade_off.points)
    assert made.priced[0].moved == ()
    heat = next(d for d in _measure(made, "heat-given").differences if d.policy == "P2")
    assert heat.mean == pytest.approx(LEAD_MJ)


def test_a_later_experiments_file_names_its_benchmark_and_reference(tmp_path: Path) -> None:
    named = BENCHMARK.named.model_dump(mode="json")
    matched = write_experiment(
        tmp_path / "portfolio", portfolio, later={"benchmark": named, "reference": None}
    )
    reference = write_loops(tmp_path / "loops", later={"benchmark": named, "reference": LOOPS})

    made = _report(matched, reference, references={})

    assert [(e.experiment_id, e.reference) for e in made.experiments] == [
        ("portfolio", None),
        ("loops", LOOPS),
    ]
    with pytest.raises(ValueError, match="is reference 'controller_loops''s experiment, not"):
        _report(matched, reference, references={reference: "economic_nmpc"})


def _spoil_scores(directory: Path) -> None:
    written = json.loads((directory / "scores" / "3.json").read_text())
    written["record_digest"] = "0" * 64
    (directory / "scores" / "3.json").write_text(json.dumps(written))


OTHER: Final = BenchmarkNamed(name="climate-spring", version=1, digest="0" * 64)


@pytest.mark.parametrize(
    ("matched", "reference", "given", "says"),
    [
        ({}, {"on": None}, {}, "scores name different benchmarks"),
        ({"on": OTHER}, {"on": OTHER}, {}, "named on another benchmark"),
        ({}, {"conditions": TUNING[:3]}, {}, "conditions are not the first matched"),
        ({"conditions": [*TUNING[:3], HELD_OUT[0]]}, None, {}, "tuning and held-out conditions"),
        ({"conditions": [{"seed": 9}]}, None, {}, "a condition the benchmark does not state"),
        ({"scenario_id": "climate_box"}, None, {}, "runs 'climate_box', layout 'default'"),
        ({}, {}, {"references": {}}, "runs 'benchmark_greenhouse_loops', layout 'default'"),
        ({}, {}, {"comparator": 9}, "the matched experiments have no policy 9"),
    ],
)
def test_directories_that_disagree_are_refused(
    tmp_path: Path,
    matched: dict[str, Any],
    reference: dict[str, Any] | None,
    given: dict[str, Any],
    says: str,
) -> None:
    made = write_experiment(tmp_path / "portfolio", portfolio, **matched)
    loops_dir = None if reference is None else write_loops(tmp_path / "loops", **reference)

    with pytest.raises(ValueError, match=says):
        _report(made, loops_dir, **given)


def _rewrite(path: Path, change: Callable[[dict[str, Any]], None]) -> None:
    written = json.loads(path.read_text())
    change(written)
    path.write_text(json.dumps(written))


def test_a_policy_given_more_than_its_budget_is_refused(tmp_path: Path) -> None:
    """A directory written before experiments named a benchmark, one of its
    policies given the full state: refused, not reported as matched."""
    matched = write_experiment(tmp_path / "portfolio", portfolio, on=None)
    truth = InformationBudget(budget_id="full_state", full_state=True, oracle=True)

    def given_the_truth(record: dict[str, Any]) -> None:
        record["policy"]["budget"] = truth.model_dump(mode="json")

    _rewrite(matched / "episodes" / "5.json", given_the_truth)
    with pytest.raises(ValueError, match="episode 5 is given information budget 'full_state'"):
        _report(matched)


def test_records_of_other_conditions_than_their_files_are_refused(tmp_path: Path) -> None:
    """The experiment's file with its conditions reordered after its
    episodes ran: each record is refused as another condition's."""
    matched = write_experiment(tmp_path / "portfolio", portfolio)

    def reordered(experiment: dict[str, Any]) -> None:
        experiment["conditions"] = experiment["conditions"][::-1]

    _rewrite(matched / "experiment.json", reordered)
    with pytest.raises(ValueError, match="episode 0's record is not that of its place"):
        _report(matched)


def test_a_reference_labelled_as_a_matched_policy_is_refused(tmp_path: Path) -> None:
    """A benchmark whose reference's id is `P0`, the matched experiment's
    first policy's label: refused, not one policy's values put for the
    other's."""
    stated = BENCHMARK.model_dump(mode="json")
    stated["references"][0]["reference_id"] = "P0"
    benchmark = Benchmark.model_validate(stated)
    matched = write_experiment(tmp_path / "portfolio", portfolio, on=None)
    loops_dir = write_loops(tmp_path / "loops", on=None)

    with pytest.raises(ValueError, match="two policies are labelled 'P0'"):
        _report(matched, loops_dir, benchmark=benchmark, references={loops_dir: "P0"})


def test_a_references_policies_are_each_labelled_by_their_place(tmp_path: Path) -> None:
    made = _report(
        write_experiment(tmp_path / "portfolio", portfolio),
        write_loops(tmp_path / "loops", names=("keep", "keep_too"), seeds=((), ())),
    )

    assert [p.label for p in made.policies][-2:] == [f"{LOOPS}/P0", f"{LOOPS}/P1"]


# The software of a matched experiment run after the first.
LATER: Final = SOFTWARE.model_copy(update={"producer_version": "0.9.1"})


def later_policy(policy: int, condition: int, seed: int | None) -> Made:
    """A policy run later, at seeds 0 to 2: 4 MJ m⁻² less heat than the
    conventional controller on each condition, its seeds averaged, its
    seeds a unit apart; as long outside its bands as the thermostat."""
    assert seed is not None
    return _made(95.0 + 5.0 * condition + seed, 3.0, 5.0, (3.0, 5.0), 1005.0)


def test_a_policy_run_later_is_compared_with_the_matched_ones(tmp_path: Path) -> None:
    """A matched experiment run later, by other software, on the same
    conditions: its policy numbered after the first's, paired with the
    comparator by condition, its seeds averaged, ranked with the others,
    and each experiment's software named."""
    first = write_experiment(tmp_path / "portfolio", portfolio)
    later = write_experiment(
        tmp_path / "later", later_policy, names=("learned",), seeds=((0, 1, 2),), software=LATER
    )
    loops_dir = write_loops(tmp_path / "loops")
    made = benchmark_report(
        BENCHMARK, [first, later, loops_dir], comparator=1, references={loops_dir: LOOPS}
    )

    assert [p.label for p in made.policies] == ["P0", "P1", "P2", "P3", "P4", LOOPS]
    learned = next(p for p in made.policies if p.label == "P4")
    assert (learned.experiment_id, learned.policy, learned.seeds) == ("later", 0, (0, 1, 2))
    heat = _measure(made, "heat-given")
    assert [d.policy for d in heat.differences] == ["P0", "P2", "P3", "P4"]
    paired = next(d for d in heat.differences if d.policy == "P4")
    assert paired.by_condition == pytest.approx([-4.0] * len(TUNING))
    (priced,) = made.priced
    stated = {p.policy: at.rank for p in priced.policies for at in p.at if at.scale == 1.0}
    assert stated == {"P0": 4, "P1": 3, "P2": 2, "P3": 5, "P4": 1, LOOPS: None}
    ran = {e.experiment_id: e.ran_with for e in made.experiments}
    assert ran == {"portfolio": (SOFTWARE,), "later": (LATER,), "loops": (SOFTWARE,)}
    assert "| P4 |" in markdown(made)
    # Paired with the comparator, a later experiment is too: on its own
    # conditions, it is refused.
    other = write_experiment(
        tmp_path / "other",
        later_policy,
        names=("learned",),
        seeds=((0, 1, 2),),
        conditions=TUNING[:3],
    )
    with pytest.raises(ValueError, match="'other''s conditions are not the first matched"):
        benchmark_report(BENCHMARK, [first, other], comparator=1)
    # A comparator is a matched policy: of the first experiment or a later one.
    assert benchmark_report(BENCHMARK, [first, later], comparator=4).comparator == "P4"


def test_references_alone_are_refused(tmp_path: Path) -> None:
    loops_dir = write_loops(tmp_path / "loops")

    with pytest.raises(ValueError, match="every directory is a reference's"):
        benchmark_report(BENCHMARK, [loops_dir], comparator=0, references={loops_dir: LOOPS})


def test_a_record_and_scores_that_disagree_are_refused(tmp_path: Path) -> None:
    matched = write_experiment(tmp_path / "portfolio", portfolio)
    _spoil_scores(matched)

    with pytest.raises(ValueError, match="episode 3's scores are another record's"):
        _report(matched)
    redefined = write_experiment(tmp_path / "redefined", portfolio)
    written = json.loads((redefined / "scores" / "0.json").read_text())
    for value in written["measures"]:
        if value["name"] == "heat-given":
            value["digest"] = "0" * 64
    (redefined / "scores" / "0.json").write_text(json.dumps(written))
    with pytest.raises(ValueError, match="is scored by another definition of 'heat-given'"):
        _report(redefined)
    with pytest.raises(ValueError, match="states no reference 'economic_nmpc'"):
        _report(
            write_experiment(tmp_path / "again", portfolio),
            write_loops(tmp_path / "loops"),
            references={tmp_path / "loops": "economic_nmpc"},
        )


def test_the_command_writes_the_same_report_each_time(
    directories: tuple[Path, Path], tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    benchmark = tmp_path / "benchmark.json"
    benchmark.write_text(BENCHMARK.model_dump_json(indent=2))
    matched, reference = (str(directory) for directory in directories)
    given = [matched, reference, "--benchmark", str(benchmark), "--comparator", "1"]
    labelled = ["--reference", reference, LOOPS]

    assert main(["report", *given, *labelled, "--out", str(tmp_path / "first")]) == 0
    assert "report written" in capsys.readouterr().out
    assert main(["report", *given, *labelled, "--out", str(tmp_path / "again")]) == 0
    for name in (REPORT_JSON, REPORT_MARKDOWN):
        assert (tmp_path / "first" / name).read_bytes() == (tmp_path / "again" / name).read_bytes()
    written = BenchmarkReport.model_validate_json((tmp_path / "first" / REPORT_JSON).read_text())
    assert written == _report(*directories)
    assert (tmp_path / "first" / REPORT_MARKDOWN).read_text() == markdown(written)
    # Without its label, the reference's directory is read as a later
    # matched one, and refused: it does not run the benchmark's house.
    assert main(["report", *given, "--out", str(tmp_path / "refused")]) == 1
    assert "runs 'benchmark_greenhouse_loops'" in capsys.readouterr().err
    # With no benchmark's file, the matched experiment's file names it, and
    # these name none.
    alone = [matched, reference, "--comparator", "1", *labelled]
    assert main(["report", *alone, "--out", str(tmp_path / "unnamed")]) == 1
    assert "names no benchmark: give its file" in capsys.readouterr().err
