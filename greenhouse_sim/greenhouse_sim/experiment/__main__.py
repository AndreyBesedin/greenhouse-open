"""Run an experiment, check one of its records (P23.3), or score its
records again (P25.3):

    python -m greenhouse_sim.experiment run experiment.json --out results/
        --jobs 8
    python -m greenhouse_sim.experiment check results/episodes/3.json
    python -m greenhouse_sim.experiment score results/

Each takes `--authorisation FILE`, who may do what on the runs (decision
0052), by default the local operator's alone: a policy's principal that
acts needs a grant, and a check or a score needs the one its run was
given. `run --jobs N` runs up to N episodes at once, each in a process of
its own given that authorisation, by default one; the records and scores
it writes are those of one job, but for the decisions' times on the
runner's timer (`experiment.paired`). An episode that fails stops it: no
other starts, those running end and are written, and it exits 1 with the
worker's traceback, naming the episode. `check` exits 1 when its digest is
not the record's, or the record cannot be read as one, saying why. `score`
scores each record whose episode replays to its digest, says of each other
why it is not scored, and exits 1 if any is not. `run` and `score` take
`--benchmark FILE`, the file of the benchmark an experiment names when it
is not packaged. A report on experiments run on a benchmark is the
evaluation's: `python -m greenhouse_sim.evaluation report` (P25.10).
"""

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path
from typing import Final

from greenhouse_protocol.benchmark import Benchmark, read_benchmark
from greenhouse_protocol.experiment import EpisodeRecord

from greenhouse_sim.experiment.paired import (
    check_record,
    refusal,
    run_experiment,
    score_experiment,
)
from greenhouse_sim.services.errors import ServiceError
from greenhouse_sim.services.gateway import LOCAL_AUTHORISATION, authorisation_file
from greenhouse_sim.services.simulator import Simulator

# A benchmark the experiment names that is not packaged: its file.
BENCHMARK_HELP: Final = "the file of the benchmark the experiment names, if it is not packaged"


def _given(args: argparse.Namespace) -> tuple[Benchmark, ...]:
    """The benchmark's file given, read; none if none is."""
    if args.benchmark is None:
        return ()
    return (read_benchmark(args.benchmark.read_text(encoding="utf-8")),)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Run an experiment, check a record of it, or score its records again."
    )
    parser.add_argument(
        "--authorisation",
        type=Path,
        default=None,
        help="a JSON file of who may do what on the runs; by default the local operator's",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="run every episode of an experiment's file")
    run.add_argument("experiment", type=Path)
    run.add_argument("--out", type=Path, required=True, help="a directory, new or empty")
    run.add_argument("--benchmark", type=Path, help=BENCHMARK_HELP)
    run.add_argument(
        "--jobs",
        type=int,
        default=1,
        help="how many episodes run at once, each in a process of its own; by default one",
    )
    check = commands.add_parser("check", help="run a record's episode again and compare")
    check.add_argument("record", type=Path)
    score = commands.add_parser(
        "score", help="run each record's episode again and score those that replay"
    )
    score.add_argument("results", type=Path, help="an experiment's directory, as run writes it")
    score.add_argument("--benchmark", type=Path, help=BENCHMARK_HELP)
    args = parser.parse_args(argv)
    try:
        authorisation = (
            LOCAL_AUTHORISATION
            if args.authorisation is None
            else authorisation_file(args.authorisation)
        )
        with Simulator(authorisation=authorisation) as simulator:
            if args.command == "run":
                run_experiment(
                    simulator,
                    args.experiment.read_bytes(),
                    args.out,
                    benchmarks=_given(args),
                    jobs=args.jobs,
                )
                return 0
            if args.command == "score":
                not_scored = score_experiment(simulator, args.results, benchmarks=_given(args))
                return 1 if not_scored else 0
            record = EpisodeRecord.model_validate_json(args.record.read_bytes())
            checked = check_record(simulator, record)
    except (OSError, ValueError, ServiceError) as error:
        print(f"refused: {refusal(error)}", file=sys.stderr)
        return 1
    if checked.same:
        print(f"the same digest, {checked.again}")
        return 0
    print(f"another digest: the record's {checked.recorded}, again {checked.again}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
