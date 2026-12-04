"""The sensor-offset experiment (`research.benchmarks.air_bias`): its
benchmarks and layouts as its command writes them, alike but for the air
temperature sensors' bias; an offset that moves the readings and nothing
else; and each policy paired with itself at no offset, condition by
condition."""

import json
from collections.abc import Iterator, Mapping, Sequence
from statistics import fmean
from typing import Any, Final

import pytest
from greenhouse_protocol.benchmark import MeasureClass, MeasureRole, NotComparable
from greenhouse_protocol.contracts.policy import PolicyIdentity
from greenhouse_protocol.experiment import Condition
from greenhouse_sim.evaluation.comparisons import Bootstrap
from greenhouse_sim.evaluation.report import (
    BenchmarkReport,
    MeasureReported,
    OnCondition,
    PolicyReported,
    PolicyValues,
)
from greenhouse_sim.experiment.paired import Experiment, departures_from, experiment_benchmark
from greenhouse_sim.services import sensors
from greenhouse_sim.services.gateway import authorisation_file
from greenhouse_sim.services.runs import RunRequest
from greenhouse_sim.services.simulator import Simulator

from greenhouse_sim.benchmarks import packaged_benchmark
from research.benchmarks import air_bias

FIRST: Final = packaged_benchmark("climate-spring", 1)
HOUR_S: Final = 3600.0
# The open-loop check's stretch of a run, and its condition.
CHECKED_S: Final = 2 * HOUR_S
CHECKED_SEED: Final = air_bias.HELD_OUT_SEEDS[0]
# A reading moved by an offset agrees with the unmoved one plus the offset to
# within the floating point of the sum.
SUMMED: Final = 1e-9
DIGEST: Final = "0" * 64


@pytest.fixture(scope="module")
def simulator() -> Iterator[Simulator]:
    with Simulator() as made:
        yield made


def test_the_files_are_as_the_command_writes_them() -> None:
    for path, text in air_bias.written().items():
        assert path.read_text(encoding="utf-8") == text, (
            f"{path.name} is stale: python -m research.benchmarks.air_bias write"
        )


@pytest.mark.parametrize("offset", air_bias.OFFSETS_K)
def test_each_benchmark_is_the_first_but_for_its_sensors_and_conditions(offset: float) -> None:
    benchmark = packaged_benchmark(air_bias.benchmark_name(offset), air_bias.VERSION)
    first = FIRST.model_dump(mode="json")
    stated = benchmark.model_dump(mode="json")

    for field in set(first) - set(air_bias.SET_HERE):
        assert stated[field] == first[field], field
    assert stated["scenario"] == first["scenario"] | {"layout": air_bias.layout_name(offset)}
    assert benchmark.conditions.tuning == FIRST.conditions.tuning
    held_out = [condition.seed for condition in benchmark.conditions.held_out]
    assert held_out == list(air_bias.HELD_OUT_SEEDS)
    # Drawn for the experiment: none of the first benchmark's conditions.
    used = {condition.seed for condition in (*FIRST.conditions.tuning, *FIRST.conditions.held_out)}
    assert not used & set(held_out)
    assert benchmark.references == ()


@pytest.mark.parametrize("offset", [each for each in air_bias.OFFSETS_K if each != 0])
def test_a_layout_moves_only_the_air_temperature_sensors_bias(offset: float) -> None:
    default = json.loads(air_bias.SOURCE_LAYOUT.read_text(encoding="utf-8"))
    moved = air_bias.layout_document(offset)

    assert {key: moved[key] for key in moved if key != "sensors"} == {
        key: default[key] for key in default if key != "sensors"
    }
    kinds = set()
    for mine, theirs in zip(moved["sensors"], default["sensors"], strict=True):
        if mine["kind"] != air_bias.AIR_TEMPERATURE:
            assert mine == theirs
            continue
        kinds.add(mine["sensor_id"])
        bias = mine["imperfections"].pop("bias")
        assert bias == pytest.approx(theirs["imperfections"]["bias"] + offset, abs=SUMMED)
        assert {**mine, "imperfections": mine["imperfections"]} == {
            **theirs,
            "imperfections": {k: v for k, v in theirs["imperfections"].items() if k != "bias"},
        }
    assert kinds == {"temperature_front", "temperature_back"}


def _readings(simulator: Simulator, layout: str) -> list[tuple[str | None, float, float, float]]:
    run = RunRequest(FIRST.scenario.scenario_id, layout=layout, seed=CHECKED_SEED)
    log = sensors.observations(simulator, run, until_s=CHECKED_S)
    return [
        (
            o.sensor_id,
            (o.timestamp - log.start).total_seconds(),
            ((o.delivered_at or o.timestamp) - log.start).total_seconds(),
            o.value,
        )
        for o in log.observations
    ]


@pytest.mark.parametrize("offset", [each for each in air_bias.OFFSETS_K if each != 0])
def test_an_offset_moves_the_readings_and_nothing_else(simulator: Simulator, offset: float) -> None:
    layout = air_bias.layout_name(offset)
    nominal = _readings(simulator, air_bias.DEFAULT_LAYOUT)
    moved = _readings(simulator, layout)
    temperature = {"temperature_front", "temperature_back"}

    # The same readings, taken and delivered at the same moments: none
    # dropped that was not dropped before, or the other way round.
    assert [each[:3] for each in moved] == [each[:3] for each in nominal]
    assert {each[0] for each in nominal} >= temperature
    for (sensor_id, _, _, value), (_, _, _, before) in zip(moved, nominal, strict=True):
        if sensor_id in temperature:
            assert value == pytest.approx(before + offset, abs=SUMMED)
        else:
            assert value == before
    # The air the sensors sampled is the same.
    run = RunRequest(FIRST.scenario.scenario_id, seed=CHECKED_SEED)
    truths = sensors.truth(simulator, run, until_s=CHECKED_S).sensors
    truths_moved = sensors.truth(
        simulator,
        RunRequest(FIRST.scenario.scenario_id, layout=layout, seed=CHECKED_SEED),
        until_s=CHECKED_S,
    ).sensors
    assert truths_moved == truths


AUTHORISATION: Final = (
    air_bias.ROOT / "research/benchmarks/climate_spring_v1/held_out/authorisation.json"
)


@pytest.mark.parametrize("split", [air_bias.PILOT, air_bias.HELD_OUT])
@pytest.mark.parametrize("offset", air_bias.OFFSETS_K)
def test_each_experiment_is_its_benchmarks_own(offset: float, split: str) -> None:
    path = air_bias.experiment_path(offset, split)
    experiment = Experiment.model_validate_json(path.read_bytes())
    first = Experiment.model_validate_json(air_bias.SOURCE_EXPERIMENT.read_bytes())

    benchmark = experiment_benchmark(experiment)
    assert benchmark is not None
    assert benchmark.name == air_bias.benchmark_name(offset)
    with Simulator(authorisation=authorisation_file(AUTHORISATION)) as simulator:
        assert departures_from(simulator, experiment, benchmark) == ()
    # The first benchmark's matched policies, with their settings, in its order.
    assert experiment.policies == first.policies
    expected = (
        benchmark.conditions.tuning[: air_bias.PILOT_CONDITIONS]
        if split == air_bias.PILOT
        else benchmark.conditions.held_out
    )
    assert experiment.conditions == expected


# -- compare -----------------------------------------------------------------

HEAT: Final = ("heat-given", "MJ m⁻²")
# Each policy's heat on two conditions, at each offset.
HEATS: Final = {
    -0.5: {"P2": [40.0, 36.0], "P3": [45.0, 41.0]},
    0.0: {"P2": [37.0, 34.0], "P3": [43.0, 40.0]},
    0.5: {"P2": [35.0, 31.0], "P3": [42.0, 38.0]},
}


def _policy(label: str, place: int) -> PolicyReported:
    return PolicyReported(
        label=label,
        experiment_id="air_bias",
        policy=place,
        reference=None,
        information="matched",
        identity=PolicyIdentity(name=f"policy_{place}", version="1"),
        factory="example:Policy",
        settings_sha256=DIGEST,
        seeds=(None,),
    )


def _measure(
    values: Mapping[str, Sequence[float | NotComparable]],
    named: tuple[str, str] = HEAT,
    role: MeasureRole = MeasureRole.COMPARED,
) -> MeasureReported:
    return MeasureReported(
        name=named[0],
        version=1,
        digest=DIGEST,
        of=None,
        unit=named[1],
        measure_class=MeasureClass.CLIMATE if role == MeasureRole.COMPARED else MeasureClass.CROP,
        role=role,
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
                mean=fmean(v for v in each if not isinstance(v, NotComparable)),
            )
            for policy, each in values.items()
        ),
        differences=(),
    )


def _report(offset: float, **changed: Any) -> BenchmarkReport:
    """A report on the benchmark at `offset`, built field by field with
    what the comparison reads."""
    fields: dict[str, Any] = {
        "benchmark": packaged_benchmark(air_bias.benchmark_name(offset), air_bias.VERSION).named,
        "conditions": (Condition(seed=201), Condition(seed=202)),
        "policies": (_policy("P2", 2), _policy("P3", 3)),
        "measures": (_measure(HEATS[offset]),),
    }
    fields.update(changed)
    return BenchmarkReport.model_construct(**fields)


BOOTSTRAP: Final = Bootstrap(resamples=200, seed=0)


def test_each_policy_is_paired_with_itself_at_no_offset() -> None:
    paired = air_bias.compare([_report(offset) for offset in air_bias.OFFSETS_K], BOOTSTRAP)

    assert [(each.policy, each.offset_k) for each in paired] == [
        ("P2", -0.5),
        ("P2", 0.5),
        ("P3", -0.5),
        ("P3", 0.5),
    ]
    warm = paired[1]
    assert (warm.measure, warm.unit) == HEAT
    assert warm.by_condition == (-2.0, -3.0)
    assert warm.mean == -2.5
    assert (warm.base_mean, warm.offset_mean) == (35.5, 33.0)
    assert warm.interval == BOOTSTRAP.interval([-2.0, -3.0])
    markdown = air_bias.comparison_markdown(paired, conditions=2)
    assert "| P2 | +0.5 K | 35.5 | 33 | -2.5 | -3 to -2 |" in markdown


def test_reports_not_of_the_experiment_are_refused() -> None:
    reports = {offset: _report(offset) for offset in air_bias.OFFSETS_K}

    with pytest.raises(ValueError, match="one report at each offset"):
        air_bias.compare([reports[0.0], reports[0.5]], BOOTSTRAP)
    first = _report(0.0, benchmark=FIRST.named)
    with pytest.raises(ValueError, match="not one of the experiment's benchmarks"):
        air_bias.compare([first, reports[-0.5], reports[0.5]], BOOTSTRAP)
    elsewhere = _report(0.5, conditions=(Condition(seed=1), Condition(seed=2)))
    with pytest.raises(ValueError, match="on other conditions"):
        air_bias.compare([reports[-0.5], reports[0.0], elsewhere], BOOTSTRAP)
    others = _report(0.5, policies=(_policy("P2", 2), _policy("P4", 4)))
    with pytest.raises(ValueError, match="of other policies"):
        air_bias.compare([reports[-0.5], reports[0.0], others], BOOTSTRAP)


def test_a_value_not_comparable_is_left_out() -> None:
    gone = NotComparable(not_comparable="no readings")
    reports = [_report(offset) for offset in air_bias.OFFSETS_K]
    reports[2] = _report(0.5, measures=(_measure({"P2": [gone, 31.0], "P3": [42.0, 38.0]}),))

    paired = air_bias.compare(reports, BOOTSTRAP)

    assert [(each.policy, each.offset_k) for each in paired] == [
        ("P2", -0.5),
        ("P3", -0.5),
        ("P3", 0.5),
    ]


def test_a_measure_only_reported_is_not_compared() -> None:
    """The crop model's harvest, reported on a climate benchmark and never
    compared (decision 0081), is left in the reports, not paired."""
    harvest = ("harvest", "g m⁻²")
    reports = [
        _report(
            offset,
            measures=(
                _measure(HEATS[offset]),
                _measure(HEATS[offset], named=harvest, role=MeasureRole.REPORTED),
            ),
        )
        for offset in air_bias.OFFSETS_K
    ]

    paired = air_bias.compare(reports, BOOTSTRAP)

    assert {each.measure for each in paired} == {HEAT[0]}
