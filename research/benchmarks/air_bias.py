"""A sensor-offset experiment's benchmarks, and its comparison (the research
priorities' next experiments, item 3).

    python -m research.benchmarks.air_bias write
    python -m research.benchmarks.air_bias compare REPORT... --out OUT

- **`write`** writes, from `climate-spring` version 1 and the benchmark
  greenhouse's default layout, a layout for each offset other than none and
  a benchmark for each offset. In each, the house's air temperature sensors
  read `offset` K from their nominal bias. The benchmarks are alike in all
  else: climate-spring v1's house, goals, measures, prices, episodes and
  tuning conditions, and held-out conditions drawn for the experiment, seeds
  201 to 210, which no run had used. None states a reference. It also writes
  the experiments that run on them, in
  `research/benchmarks/climate_spring_air_bias_v1/`: for each offset, a
  pilot on the first tuning condition and the held-out run, each of
  climate-spring v1's five matched policies with the settings its held-out
  run gave them. The files are committed (decision 0063, rule 3, read by the
  package and the runner); a test holds them to this command.
- **`compare`** reads each benchmark's report (`greenhouse_sim.evaluation
  report`, its `report.json`), one at each offset, and pairs each policy at
  each offset with itself at no offset, condition by condition. For each
  whole measure the benchmarks compare it gives the difference's mean over
  the conditions and its 95 % interval, by the reports' own bootstrap. A
  measure they only report, such as the crop model's harvest, is never
  compared (decision 0081) and stays in the reports. It
  refuses reports whose benchmarks are not the ones written here, or whose
  conditions or policies differ. It writes `comparison.json` and
  `comparison.md` into `OUT`.

An offset moves what the sensors read, never the house's air, and leaves
every random draw as it was. A sensor's noise and dropout are drawn from
its run's seed, and its bias is added after them (`sensors.air`), so the
experiment varies one factor.
"""

import argparse
import json
import sys
from collections.abc import Callable, Mapping, Sequence
from dataclasses import dataclass
from pathlib import Path
from statistics import fmean
from typing import Any, Final

from greenhouse_protocol.benchmark import MeasureRole, NotComparable, read_benchmark
from greenhouse_sim.evaluation.comparisons import Bootstrap
from greenhouse_sim.evaluation.report import BenchmarkReport, MeasureReported

from greenhouse_sim import benchmarks as packaged

ROOT: Final = Path(__file__).resolve().parents[2]
BENCHMARKS: Final = ROOT / "greenhouse_sim/greenhouse_sim/benchmarks"
LAYOUTS: Final = ROOT / "greenhouse_sim/greenhouse_sim/scenarios/layouts/benchmark_greenhouse"
SOURCE_BENCHMARK: Final = BENCHMARKS / "climate-spring.v1.json"
SOURCE_LAYOUT: Final = LAYOUTS / "default.json"
EXPERIMENTS: Final = ROOT / "research/benchmarks/climate_spring_air_bias_v1"
# The matched policies and their settings: those of climate-spring v1's
# held-out run, unchanged, so that each keeps its label (`P0` to `P4`).
SOURCE_EXPERIMENT: Final = ROOT / "research/benchmarks/climate_spring_v1/held_out/matched.json"
# The pilot's conditions: the first tuning condition, to size the run.
PILOT: Final = "pilot"
HELD_OUT: Final = "held_out"
PILOT_CONDITIONS: Final = 1
DEFAULT_LAYOUT: Final = "default"
# The offsets, in K, from the sensors' nominal bias; none is the comparison's
# base. Fixed before any of them ran.
OFFSETS_K: Final = (-0.5, 0.0, 0.5)
BASE_K: Final = 0.0
# The kind of sensor an offset moves: the house's air temperature. The
# weather station's outside air is another kind, left as it is.
AIR_TEMPERATURE: Final = "temperature"
# The held-out conditions, drawn for the experiment: seeds no run had used.
HELD_OUT_SEEDS: Final = tuple(range(201, 211))
VERSION: Final = 1
# The fields in which the benchmarks may differ from climate-spring v1's,
# each set by `benchmark_document`.
SET_HERE: Final = ("name", "version", "description", "scenario", "conditions", "references")


def _parts(offset_k: float) -> list[str]:
    """An offset's words in a name: `0`, or `plus 0 5`, `minus 0 5`."""
    if offset_k == BASE_K:
        return ["0"]
    sign = "plus" if offset_k > 0 else "minus"
    return [sign, *f"{abs(offset_k):g}".split(".")]


def layout_name(offset_k: float) -> str:
    """A layout's name: its words joined by underscores, as a layout's name
    must be (`scenarios.layout_files`)."""
    if offset_k == BASE_K:
        return DEFAULT_LAYOUT
    return "_".join(["air", "bias", *_parts(offset_k)])


def benchmark_name(offset_k: float) -> str:
    """A benchmark's name: its words joined by hyphens, as a benchmark's
    name must be (`greenhouse_protocol.benchmark`)."""
    return "-".join(["climate", "spring", "air", "bias", *_parts(offset_k)])


def _said(offset_k: float) -> str:
    if offset_k == BASE_K:
        return "at their nominal bias"
    return f"{abs(offset_k):g} K {'above' if offset_k > 0 else 'below'} their nominal bias"


def _read(path: Path) -> dict[str, Any]:
    document: dict[str, Any] = json.loads(path.read_text(encoding="utf-8"))
    return document


def _text(document: Mapping[str, Any]) -> str:
    """A document as the repository's JSON files are written."""
    return json.dumps(document, indent=2, ensure_ascii=False) + "\n"


def layout_document(offset_k: float) -> dict[str, Any]:
    """The default layout with each air temperature sensor's bias moved by
    `offset_k`."""
    document = _read(SOURCE_LAYOUT)
    moved = 0
    for sensor in document["sensors"]:
        if sensor.get("kind") != AIR_TEMPERATURE:
            continue
        imperfections = sensor["imperfections"]
        imperfections["bias"] = round(imperfections["bias"] + offset_k, 9)
        moved += 1
    if moved == 0:
        raise ValueError(f"{SOURCE_LAYOUT.name} has no {AIR_TEMPERATURE} sensor to move")
    return document


def benchmark_document(offset_k: float) -> dict[str, Any]:
    """climate-spring v1, its name, description, layout, held-out
    conditions and references set for `offset_k`."""
    document = _read(SOURCE_BENCHMARK)
    document["name"] = benchmark_name(offset_k)
    document["version"] = VERSION
    document["description"] = (
        "climate-spring version 1 on conditions of its own, its house's air temperature"
        f" sensors reading {_said(offset_k)}: one of the sensor-offset experiment's benchmarks,"
        f" at offsets of {', '.join(f'{offset:+g}' for offset in OFFSETS_K)} K, alike in all"
        " else. Its house, goals, measures, prices, episodes and tuning conditions are"
        " climate-spring v1's; its held-out conditions, seeds 201 to 210, were drawn for the"
        " experiment; it states no reference."
    )
    document["scenario"]["layout"] = layout_name(offset_k)
    document["conditions"]["held_out"] = [
        {"seed": seed, "weather": None, "duration_days": None} for seed in HELD_OUT_SEEDS
    ]
    document["references"] = []
    return document


def experiment_document(offset_k: float, split: str) -> dict[str, Any]:
    """climate-spring v1's matched held-out experiment, on the benchmark at
    `offset_k` and its layout, on the pilot's or the held-out conditions."""
    document = _read(SOURCE_EXPERIMENT)
    benchmark = benchmark_document(offset_k)
    named = read_benchmark(_text(benchmark)).named
    conditions = benchmark["conditions"]
    document["conditions"] = (
        conditions["tuning"][:PILOT_CONDITIONS] if split == PILOT else conditions["held_out"]
    )
    document["benchmark"] = named.model_dump(mode="json")
    document["experiment_id"] = "_".join(["air_bias", split, *_parts(offset_k)])
    document["layout"] = layout_name(offset_k)
    return document


def experiment_path(offset_k: float, split: str) -> Path:
    return EXPERIMENTS / split / f"{'_'.join(['offset', *_parts(offset_k)])}.json"


def written() -> dict[Path, str]:
    """Each file `write` writes, and its text."""
    files = {
        BENCHMARKS / f"{benchmark_name(offset)}.v{VERSION}.json": _text(benchmark_document(offset))
        for offset in OFFSETS_K
    }
    files |= {
        experiment_path(offset, split): _text(experiment_document(offset, split))
        for split in (PILOT, HELD_OUT)
        for offset in OFFSETS_K
    }
    files |= {
        LAYOUTS / f"{layout_name(offset)}.json": _text(layout_document(offset))
        for offset in OFFSETS_K
        if offset != BASE_K
    }
    return files


# -- compare -----------------------------------------------------------------


@dataclass(frozen=True)
class Paired:
    """A policy at an offset against itself at none, on one measure: each
    condition's difference, their mean and its interval."""

    measure: str
    unit: str
    policy: str
    offset_k: float
    base_mean: float
    offset_mean: float
    by_condition: tuple[float, ...]
    mean: float
    interval: tuple[float, float]


def _offset_of(report: BenchmarkReport) -> float:
    for offset in OFFSETS_K:
        if report.benchmark.name == benchmark_name(offset):
            return offset
    raise ValueError(f"{report.benchmark.name!r} is not one of the experiment's benchmarks")


def _alike(reports: Mapping[float, BenchmarkReport]) -> None:
    """Refuses reports that are not one at each offset, on the packaged
    benchmarks as written here, on the same conditions, of the same
    policies."""
    if sorted(reports) != sorted(OFFSETS_K):
        raise ValueError(f"one report at each offset {OFFSETS_K}, not at {sorted(reports)}")
    for offset, report in reports.items():
        stated = packaged.packaged_benchmark(benchmark_name(offset), VERSION)
        if stated.named != report.benchmark:
            raise ValueError(f"the report at {offset:+g} K is not on {stated.named}")
    base = reports[BASE_K]
    for offset, report in reports.items():
        if report.conditions != base.conditions:
            raise ValueError(f"the report at {offset:+g} K is on other conditions")
        policies = [(p.label, p.identity, p.settings_sha256) for p in report.policies]
        if policies != [(p.label, p.identity, p.settings_sha256) for p in base.policies]:
            raise ValueError(f"the report at {offset:+g} K is of other policies")


def _values(reported: MeasureReported, policy: str) -> list[float] | None:
    """A policy's value on each condition, none if one is not comparable."""
    (values,) = [each for each in reported.values if each.policy == policy]
    found = [each.mean for each in values.by_condition]
    if any(isinstance(value, NotComparable) for value in found):
        return None
    return [float(value) for value in found if not isinstance(value, NotComparable)]


def compare(reports: Sequence[BenchmarkReport], bootstrap: Bootstrap) -> list[Paired]:
    """Each policy at each offset against itself at none, on each whole
    measure the benchmarks compare, in the base report's order."""
    by_offset = {_offset_of(report): report for report in reports}
    if len(by_offset) != len(reports):
        raise ValueError("two reports at one offset")
    _alike(by_offset)
    base = by_offset[BASE_K]
    paired = []
    for reported in base.measures:
        # A part of a measure (a device, a status) is not paired, and a
        # measure only reported, such as the crop's harvest, never compared.
        if reported.of is not None or reported.role != MeasureRole.COMPARED:
            continue
        for policy in base.policies:
            at_base = _values(reported, policy.label)
            for offset in OFFSETS_K:
                if offset == BASE_K or at_base is None:
                    continue
                (other,) = [
                    each
                    for each in by_offset[offset].measures
                    if (each.name, each.version, each.of) == (reported.name, reported.version, None)
                ]
                at_offset = _values(other, policy.label)
                if at_offset is None:
                    continue
                differences = tuple(
                    mine - theirs for mine, theirs in zip(at_offset, at_base, strict=True)
                )
                paired.append(
                    Paired(
                        measure=reported.name,
                        unit=reported.unit,
                        policy=policy.label,
                        offset_k=offset,
                        base_mean=fmean(at_base),
                        offset_mean=fmean(at_offset),
                        by_condition=differences,
                        mean=fmean(differences),
                        interval=bootstrap.interval(differences),
                    )
                )
    return paired


def _figure(value: float) -> str:
    return "0" if value == 0 else f"{value:.4g}"


def comparison_markdown(paired: Sequence[Paired], conditions: int) -> str:
    lines = [
        "# The sensor-offset experiment: each policy against itself at no offset",
        "",
        f"Each difference is a policy's value at the offset less its own at none, on each of"
        f" the {conditions} conditions; its mean over them, and its 95 % interval by a"
        " percentile bootstrap over the conditions, as the reports' own.",
        "",
    ]
    measures = list(dict.fromkeys((each.measure, each.unit) for each in paired))
    for measure, unit in measures:
        lines += [
            f"## `{measure}` ({unit})",
            "",
            "| Policy | Offset | At none | At the offset | Difference | 95 % interval |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        lines += [
            f"| {each.policy} | {each.offset_k:+g} K | {_figure(each.base_mean)}"
            f" | {_figure(each.offset_mean)} | {_figure(each.mean)}"
            f" | {_figure(each.interval[0])} to {_figure(each.interval[1])} |"
            for each in paired
            if each.measure == measure
        ]
        lines.append("")
    return "\n".join(lines)


def _read_report(path: Path) -> BenchmarkReport:
    return BenchmarkReport.model_validate_json(path.read_bytes())


def main(argv: Sequence[str] | None = None, *, said: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m research.benchmarks.air_bias",
        description="The sensor-offset experiment's benchmarks, and its comparison.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("write", help="write the benchmarks and layouts")
    comparing = commands.add_parser("compare", help="pair each offset with none")
    comparing.add_argument("reports", type=Path, nargs="+", help="each benchmark's report.json")
    comparing.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    if args.command == "write":
        for path, text in written().items():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            said(str(path.relative_to(ROOT)))
        return 0
    reports = [_read_report(path) for path in args.reports]
    stated = reports[0].bootstrap
    bootstrap = Bootstrap(
        resamples=stated.resamples, seed=stated.seed, confidence=stated.confidence
    )
    paired = compare(reports, bootstrap)
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "comparison.json").write_text(
        json.dumps([each.__dict__ for each in paired], indent=1, allow_nan=False) + "\n"
    )
    conditions = len(reports[0].conditions)
    (args.out / "comparison.md").write_text(comparison_markdown(paired, conditions))
    said(str(args.out / "comparison.md"))
    return 0


if __name__ == "__main__":
    sys.exit(main())
