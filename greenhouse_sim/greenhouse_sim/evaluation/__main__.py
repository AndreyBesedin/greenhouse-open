"""Report on experiments run on a benchmark (P25.10), from their
directories as `python -m greenhouse_sim.experiment run` writes them:

    python -m greenhouse_sim.evaluation report results/ loops/ --comparator 1
        --out report/

`report` reads the matched experiment's directory, any later matched
experiment's on the same conditions, and one for each reference, a
directory labelled with `--reference` where its file does not say whose it
is, on the benchmark the first directory's file names,
packaged or given by `--benchmark`, or the one given when it names none,
and writes `report.json` and `report.md` into `--out` (`evaluation.report`).
It runs nothing, and exits 1, saying why, when the directories are
refused.
"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from greenhouse_protocol.benchmark import Benchmark, read_benchmark

from greenhouse_sim.benchmarks import benchmark_named
from greenhouse_sim.evaluation.experiment_directory import EXPERIMENT_FILE
from greenhouse_sim.evaluation.report import ExperimentFile, benchmark_report
from greenhouse_sim.evaluation.report_markdown import write_report


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Report on experiments run on a benchmark.")
    commands = parser.add_subparsers(dest="command", required=True)
    report = commands.add_parser(
        "report", help="report on experiments run on a benchmark, from their directories"
    )
    report.add_argument(
        "results",
        type=Path,
        nargs="+",
        help="the matched experiment's directory, any later matched one's, one for each reference",
    )
    report.add_argument(
        "--benchmark",
        type=Path,
        help="the benchmark's file, if the experiments' is not packaged or their files name none",
    )
    report.add_argument(
        "--comparator",
        type=int,
        required=True,
        help="the matched policy the others are paired with, by its place from 0, numbered"
        " through the matched experiments in the order given",
    )
    report.add_argument(
        "--reference",
        nargs=2,
        action="append",
        default=[],
        metavar=("DIRECTORY", "REFERENCE"),
        help="a directory run for the benchmark's reference of this id",
    )
    report.add_argument("--out", type=Path, required=True, help="where the report is written")
    args = parser.parse_args(argv)
    try:
        given = () if args.benchmark is None else (read_benchmark(args.benchmark.read_text()),)
        benchmark = _benchmark_of(args.results[0], given)
        made = benchmark_report(
            benchmark,
            args.results,
            comparator=args.comparator,
            references={Path(directory): reference for directory, reference in args.reference},
        )
        write_report(made, args.out)
    except (OSError, ValueError) as error:
        print(f"refused: {error}", file=sys.stderr)
        return 1
    print(f"report written into {args.out}")
    return 0


def _benchmark_of(results: Path, given: Sequence[Benchmark]) -> Benchmark:
    """The benchmark a matched experiment's file names, among the packaged
    ones and those given; the one given, if its file names none."""
    experiment = ExperimentFile.model_validate_json((results / EXPERIMENT_FILE).read_bytes())
    if experiment.benchmark is not None:
        return benchmark_named(experiment.benchmark, given)
    if not given:
        raise ValueError(f"{results}'s experiment names no benchmark: give its file")
    return given[0]


if __name__ == "__main__":
    raise SystemExit(main())
