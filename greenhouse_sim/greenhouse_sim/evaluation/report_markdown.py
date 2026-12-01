"""A benchmark's report written (P25.10): in JSON, as `report.BenchmarkReport`
holds it, and in Markdown for a reader, each section a table, both the same
bytes for the same report.
"""

from collections.abc import Iterable, Mapping, Sequence
from pathlib import Path
from typing import Final

from greenhouse_protocol.benchmark import (
    MeasureClass,
    MeasureNamed,
    MeasureRole,
    MeasureValue,
    NotComparable,
)
from greenhouse_protocol.experiment import Condition, Software

from greenhouse_sim.evaluation.report import (
    PENALTY_SCALES,
    BenchmarkReport,
    MeasureReported,
    OnCondition,
    PolicyReported,
    PricedRanking,
    TradeOff,
)

REPORT_JSON: Final = "report.json"
REPORT_MARKDOWN: Final = "report.md"
# How many significant digits the Markdown gives a number; the JSON gives
# each in full.
DIGITS: Final = 4


def write_report(report: BenchmarkReport, out: Path) -> None:
    """Writes the report into `out`, made if it is not there: `report.json`
    and `report.md`, in place of any there."""
    out.mkdir(parents=True, exist_ok=True)
    (out / REPORT_JSON).write_text(report.model_dump_json(indent=2) + "\n", encoding="utf-8")
    (out / REPORT_MARKDOWN).write_text(markdown(report), encoding="utf-8")


def markdown(report: BenchmarkReport) -> str:
    """The report for a reader, in Markdown, its sections those
    `evaluation.report` names, each number to its first four significant
    digits."""
    policies = {policy.label: policy for policy in report.policies}
    lines = [
        f"# Benchmark `{report.benchmark.name}`, version {report.benchmark.version}: a report",
        "",
        *_summary(report, policies),
        "",
        "## Policies",
        "",
        *_table(
            ["Policy", "Information", "Identity", "Factory", "Settings SHA-256", "Seeds"],
            [
                [
                    policy.label,
                    policy.information,
                    f"`{policy.identity.name}` {policy.identity.version}",
                    f"`{policy.factory}`",
                    f"`{policy.settings_sha256}`",
                    _seeds(policy.seeds),
                ]
                for policy in report.policies
            ],
        ),
        "",
        "## Measures compared",
    ]
    for measure in report.measures:
        if measure.role == MeasureRole.COMPARED:
            lines += ["", *_measure_lines(measure, report, policies)]
    lines += ["", "## Feasibility", "", *_feasibility_lines(report)]
    lines += ["", "## Trade-off: heat given against hours outside the band", ""]
    lines += _trade_off_lines(report.trade_off, policies)
    lines += ["", "## Priced ranking", ""]
    for ranking in report.priced:
        lines += [*_priced_lines(ranking, policies), ""]
    if not report.priced:
        lines += ["The benchmark compares no priced score.", ""]
    reported = [m for m in report.measures if m.role == MeasureRole.REPORTED]
    lines += ["## Predictions, never compared", ""]
    lines += (
        [
            "What the benchmark reports alone, such as the crop model's harvest: shown for each"
            " policy, never compared, ranked or priced."
        ]
        if reported
        else ["The benchmark reports no measure alone."]
    )
    for measure in reported:
        lines += ["", *_measure_lines(measure, report, policies)]
    lines += ["", "## References", "", *_reference_lines(report)]
    lines += ["", "## Records", "", *_record_lines(report)]
    lines += ["", "## Experiments and software", "", *_experiment_lines(report)]
    return "\n".join(lines) + "\n"


def _number(value: float) -> str:
    return f"{value:.{DIGITS}g}"


def _cell(value: MeasureValue) -> str:
    return "n/c" if isinstance(value, NotComparable) else _number(value)


def _seeds(seeds: Sequence[int | None]) -> str:
    return ", ".join("none" if seed is None else str(seed) for seed in seeds)


def _named(named: MeasureNamed) -> str:
    return f"`{named.name}` v{named.version}"


def _shown(label: str, policies: Mapping[str, PolicyReported]) -> str:
    """A policy's label, with what a reference is given."""
    policy = policies[label]
    return label if policy.reference is None else f"{label} ({policy.information})"


def _table(header: Sequence[str], rows: Sequence[Sequence[str]]) -> list[str]:
    return [
        f"| {' | '.join(header)} |",
        f"|{'|'.join(' --- ' for _ in header)}|",
        *(f"| {' | '.join(row)} |" for row in rows),
    ]


def _reasons(values: Iterable[MeasureValue]) -> list[str]:
    reasons = sorted({v.not_comparable for v in values if isinstance(v, NotComparable)})
    return ["", "n/c, not comparable: " + "; ".join(reasons) + "."] if reasons else []


def _summary(report: BenchmarkReport, policies: Mapping[str, PolicyReported]) -> list[str]:
    benchmark, bootstrap = report.benchmark, report.bootstrap
    scored = (
        "each episode on the benchmark itself"
        if report.scored_on is not None
        else "each episode on no benchmark: on the packaged measures over the whole episode,"
        " with no warm-up, goal or price of a benchmark's, so that a constraint and a priced"
        " score are not comparable"
    )
    conditions = "; ".join(
        f"{at}, {_condition(condition)}" for at, condition in enumerate(report.conditions)
    )
    comparator = policies[report.comparator]
    return [
        f"- **Benchmark:** `{benchmark.name}` version {benchmark.version},"
        f" SHA-256 `{benchmark.digest}`.",
        f"- **Scored:** {scored}.",
        f"- **Conditions:** {len(report.conditions)} of the benchmark's"
        f" {'held-out' if report.held_out else 'tuning'} conditions, the same for every"
        f" experiment: {conditions}.",
        f"- **Comparator:** {report.comparator}, `{comparator.identity.name}`"
        f" {comparator.identity.version}; each other matched policy is paired with it by"
        " condition.",
        "- **Statistics:** a stochastic policy's seeds are averaged on each condition, ± their"
        " sample standard deviation. A difference's mean over the conditions is given with its"
        f" {_number(bootstrap.confidence * 100)} % interval, by a percentile bootstrap over the"
        f" conditions, {bootstrap.resamples} resamples from seed {bootstrap.seed}. A value not"
        " comparable is shown as n/c, with its reason, and never averaged.",
        "- **References** are shown beside the matched policies, with what they are given,"
        " and never ranked with them nor paired with the comparator.",
    ]


def _condition(condition: Condition) -> str:
    """A condition in words, each part its scenario's when it names none."""
    seed = "its scenario's seed" if condition.seed is None else f"seed {condition.seed}"
    weather = "its scenario's weather" if condition.weather is None else f"`{condition.weather}`"
    days = "" if condition.duration_days is None else f", {condition.duration_days} d"
    return f"{seed}, {weather}{days}"


def _on_cell(on: OnCondition) -> str:
    if isinstance(on.mean, NotComparable):
        return "n/c"
    return _number(on.mean) if on.sd is None else f"{_number(on.mean)} ± {_number(on.sd)}"


def _measure_lines(
    measure: MeasureReported, report: BenchmarkReport, policies: Mapping[str, PolicyReported]
) -> list[str]:
    of = "" if measure.of is None else f", of `{measure.of}`"
    prediction = (
        ": the crop model's prediction" if measure.measure_class == MeasureClass.CROP else ""
    )
    conditions = [f"Condition {at}" for at in range(len(report.conditions))]
    lines = [
        f"### `{measure.name}` v{measure.version}{of} ({measure.unit}){prediction}",
        "",
        *_table(
            ["Policy", *conditions, "Mean"],
            [
                [
                    _shown(values.policy, policies),
                    *(_on_cell(on) for on in values.by_condition),
                    _cell(values.mean),
                ]
                for values in measure.values
            ],
        ),
        *_reasons(on.mean for values in measure.values for on in values.by_condition),
    ]
    if measure.differences:
        confidence = f"{_number(report.bootstrap.confidence * 100)} % interval"
        lines += [
            "",
            f"Less {report.comparator}'s, paired by condition:",
            "",
            *_table(
                ["Policy", *conditions, "Mean", confidence, "Conditions"],
                [
                    [
                        difference.policy,
                        *(_cell(value) for value in difference.by_condition),
                        _cell(difference.mean),
                        "none"
                        if difference.interval is None
                        else f"{_number(difference.interval[0])} to"
                        f" {_number(difference.interval[1])}",
                        str(difference.conditions),
                    ]
                    for difference in measure.differences
                ],
            ),
            *_reasons(
                value for difference in measure.differences for value in difference.by_condition
            ),
        ]
    return lines


def _feasibility_lines(report: BenchmarkReport) -> list[str]:
    if not report.feasibility:
        return [
            "The benchmark compares no measure of how far outside a constraint an episode goes."
        ]
    lines = [
        "An episode meets a constraint when how far outside its bounds it went, integrated, is"
        " within the benchmark's tolerance. Each episode that does not is named here, and kept"
        " in every other table."
    ]
    policies = {policy.label: policy for policy in report.policies}
    for constraint in report.feasibility:
        lines += [
            "",
            f"### `{constraint.goal}`: {_named(constraint.measure)} within"
            f" {_number(constraint.tolerance)} {constraint.unit}",
            "",
            *_table(
                ["Policy", "Met", "Not met", "Not comparable"],
                [
                    [
                        _shown(each.policy, policies),
                        str(each.met),
                        str(len(each.not_met)),
                        str(each.not_comparable),
                    ]
                    for each in constraint.policies
                ],
            ),
        ]
        not_met = [
            f"- {each.policy}: episode {n.episode} of `{n.experiment_id}`"
            f" (condition {n.condition}, seed {_seeds([n.seed])}),"
            f" {_number(n.value)} {constraint.unit}"
            for each in constraint.policies
            for n in each.not_met
        ]
        if not_met:
            lines += ["", "Not met:", "", *not_met]
    return lines


def _trade_off_lines(trade_off: TradeOff, policies: Mapping[str, PolicyReported]) -> list[str]:
    if trade_off.heat is None or trade_off.not_drawn is not None:
        return [f"Not drawn: {trade_off.not_drawn}."]
    hours = " and ".join(_named(named) for named in trade_off.hours)
    return [
        f"Each policy's {_named(trade_off.heat)} against its hours outside the band, {hours}"
        " summed, each a mean over the conditions. On the front: no other matched policy has as"
        " little of both and less of one.",
        "",
        *_table(
            ["Policy", "Heat given", "Hours outside", "On the front"],
            [
                [
                    _shown(point.policy, policies),
                    _cell(point.heat),
                    _cell(point.hours_outside),
                    "not compared"
                    if point.on_front is None
                    else ("yes" if point.on_front else "no"),
                ]
                for point in trade_off.points
            ],
        ),
        *_reasons(value for p in trade_off.points for value in (p.heat, p.hours_outside)),
    ]


def _scale(scale: float) -> str:
    return f"×{_number(scale)}"


def _priced_lines(ranking: PricedRanking, policies: Mapping[str, PolicyReported]) -> list[str]:
    penalties = ", ".join(f"`{price}`" for price in ranking.penalties) or "none"
    lines = [
        f"### {_named(ranking.measure)} ({ranking.unit})",
        "",
        "Worked out again from the measures it weighs, at the benchmark's prices, its penalty"
        f" prices ({penalties}) at half, as stated and double, and its other prices as stated;"
        " each a mean over the conditions, ranked the least first. Its penalties are a"
        " convention the benchmark states, not a loss a greenhouse measured; it is shown beside"
        " the measures it weighs, never in their place.",
        "",
        *_table(
            ["Policy", *(f"{_scale(s)}{h}" for s in PENALTY_SCALES for h in ("", " rank"))],
            [
                [
                    _shown(priced.policy, policies),
                    *(
                        cell
                        for at in priced.at
                        for cell in (_cell(at.score), "—" if at.rank is None else str(at.rank))
                    ),
                ]
                for priced in ranking.policies
            ],
        ),
        *_reasons(at.score for priced in ranking.policies for at in priced.at),
        "",
    ]
    if ranking.moved:
        lines += [
            "The ranking turns on the penalty prices:",
            "",
            *(
                f"- {_scale(moved.scale)}: {moved.policy} ranks {moved.rank},"
                f" {moved.stated} at the stated prices"
                for moved in ranking.moved
            ),
        ]
    else:
        lines += ["The ranking is the same at half, the stated and double penalty prices."]
    lines += [
        "",
        *_table(
            ["Price", "Value", "Unit", "A convention", "Source", "Date"],
            [
                [
                    f"`{price.price_id}`",
                    _number(price.value),
                    price.unit,
                    "yes" if price.convention else "no",
                    price.source.citation,
                    price.source.date.isoformat(),
                ]
                for price in ranking.prices
            ],
        ),
    ]
    return lines


def _reference_lines(report: BenchmarkReport) -> list[str]:
    if not report.references:
        return ["None was read."]
    run_by = {e.reference: e.experiment_id for e in report.experiments}
    return [
        "Each run as an experiment of its own, on the same conditions, as it departs from the"
        " benchmark in its scenario or its budget.",
        "",
        *_table(
            ["Reference", "Information", "Description", "Experiment"],
            [
                [
                    reference.reference_id,
                    reference.information,
                    reference.description,
                    f"`{run_by[reference.reference_id]}`",
                ]
                for reference in report.references
            ],
        ),
    ]


def _record_lines(report: BenchmarkReport) -> list[str]:
    return _table(
        ["Experiment", "Episode", "Policy", "Condition", "Seed", "Record SHA-256"],
        [
            [
                f"`{record.experiment_id}`",
                str(record.episode),
                record.policy,
                str(record.condition),
                _seeds([record.seed]),
                f"`{record.record_digest}`",
            ]
            for record in report.records
        ],
    )


def _software(software: Software) -> str:
    return (
        f"{software.producer} {software.producer_version}, protocol"
        f" {software.protocol_version}, Python {software.python},"
        f" commit {software.commit or 'none'}"
    )


def _experiment_lines(report: BenchmarkReport) -> list[str]:
    lines = _table(
        ["Experiment", "File SHA-256", "Reference", "Episodes", "Decisions", "Their time (s)"],
        [
            [
                f"`{e.experiment_id}`",
                f"`{e.experiment_sha256}`",
                e.reference or "none",
                str(e.episodes),
                str(e.decisions),
                _number(e.decisions_took_s),
            ]
            for e in report.experiments
        ],
    )
    for e in report.experiments:
        lines += [
            "",
            f"`{e.experiment_id}` ran with {'; '.join(map(_software, e.ran_with))};"
            f" scored with {'; '.join(map(_software, e.scored_with))}.",
        ]
    lines += [
        "",
        "The runner records no wall time for an experiment: the decisions' time is the"
        " policies' own, on the runner's timer.",
    ]
    return lines
