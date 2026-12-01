"""The benchmarks packaged with the simulator (P25.4, decision 0081).

Each is a file in this folder, `<name>.v<version>.json`, read through the
protocol's `Benchmark` and refused if its file is not one
(`Benchmark.refusals`). A packaged benchmark is frozen: a change to it is a
new version, in a file of its own, and results on two versions are not
compared. An experiment names the benchmark it runs by name, version and
digest (`benchmark_named`), and the runner takes the benchmark's scenario,
conditions, episodes and goals from it (`greenhouse_sim.experiment.paired`).
"""

from collections.abc import Iterable
from functools import cache
from importlib.resources import files

from greenhouse_protocol.benchmark import Benchmark, BenchmarkNamed, read_benchmark


@cache
def packaged_benchmarks() -> tuple[Benchmark, ...]:
    """The packaged benchmarks, by name then version; each file is named for
    its benchmark's name and version, and refused if it is not one."""
    benchmarks = []
    for path in files(__package__).iterdir():
        if not path.name.endswith(".json"):
            continue
        benchmark = read_benchmark(path.read_text(encoding="utf-8"))
        if path.name != f"{benchmark.name}.v{benchmark.version}.json":
            raise ValueError(f"{path.name} holds {benchmark.name} version {benchmark.version}")
        refusals = benchmark.refusals()
        if refusals:
            raise ValueError(f"{path.name} is not a benchmark's file: {'; '.join(refusals)}")
        benchmarks.append(benchmark)
    return tuple(sorted(benchmarks, key=lambda benchmark: (benchmark.name, benchmark.version)))


def packaged_benchmark(name: str, version: int) -> Benchmark:
    """A packaged benchmark, by name and version."""
    for benchmark in packaged_benchmarks():
        if (benchmark.name, benchmark.version) == (name, version):
            return benchmark
    raise KeyError(f"no packaged benchmark {name!r} at version {version}")


def benchmark_named(named: BenchmarkNamed, given: Iterable[Benchmark] = ()) -> Benchmark:
    """The benchmark an experiment names, among the packaged ones and those
    `given`, such as one read from a file: refused if none has its name and
    version, or if its digest is another, so that an experiment runs the
    benchmark it was written for or none; and refused, as a packaged one
    is, if its file is not a benchmark's (`Benchmark.refusals`)."""
    for benchmark in (*given, *packaged_benchmarks()):
        if (benchmark.name, benchmark.version) != (named.name, named.version):
            continue
        if benchmark.digest != named.digest:
            raise ValueError(
                f"benchmark {named.name!r} version {named.version} has digest"
                f" {benchmark.digest}, not {named.digest}: it is not the one named"
            )
        refusals = benchmark.refusals()
        if refusals:
            raise ValueError(
                f"benchmark {named.name!r} version {named.version} is not a benchmark's file:"
                f" {'; '.join(refusals)}"
            )
        return benchmark
    raise ValueError(f"there is no benchmark {named.name!r} at version {named.version}")
