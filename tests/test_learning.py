"""The matched learning policy (`research.learning`): the levels it sets
from its outputs; its networks' file, read back and refused when it is not
the one its settings name; the policy run as any policy is; its training
episodes reading what the policy reads, through the same runner; its reward
weighing what the benchmark's priced score weighs; and the experiments its
training writes for validation and for the held-out run.

The training itself needs the `learning` dependency group: it is run by
hand (`research.learning.train`), and a short one stopped and gone on with
where the group is installed (marked slow); without it, the state a
stopped training goes on from, refused unless left as it was kept."""

import dataclasses
import hashlib
import json
import os
import shutil
from collections.abc import Iterator
from pathlib import Path
from typing import Final

import numpy as np
import pytest
from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.benchmark import EpisodeScores, MeasureScored
from greenhouse_protocol.outcome import OutcomeStatus
from greenhouse_sim.evaluation.experiment_directory import EXPERIMENT_FILE, SCORES
from greenhouse_sim.experiment import Episode, PolicyEntry, run_episode
from greenhouse_sim.experiment.paired import Experiment, departures_from, experiment_benchmark
from greenhouse_sim.services.gateway import authorisation_file
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.services.system import software
from pydantic import JsonValue

from greenhouse_sim.benchmarks import packaged_benchmark
from research.learning import episodes as training
from research.learning import policy as learned
from research.learning import train
from research.learning.features import INPUTS, OUTPUTS, level_of

ROOT: Final = Path(__file__).resolve().parents[1]
CONFIG: Final = ROOT / "research/benchmarks/climate_spring_learning_v1/training.json"
AUTHORISATION: Final = ROOT / "research/benchmarks/climate_spring_v1/held_out/authorisation.json"
# A short episode: two hours, and a decision every five minutes from its
# start through its end.
SHORT_S: Final = 2 * 3600.0
DECISIONS: Final = 25
# Outputs that ask for the heater at 0.6 and the vents shut.
HEATER_OUTPUT: Final = 0.2
VENTS_OUTPUT: Final = -1.0


def _constant(
    outputs: tuple[float, float], hidden: int = 4
) -> list[tuple[list[list[float]], list[float]]]:
    """A network whose outputs are `outputs` whatever it reads."""
    return [
        ([[0.0] * len(INPUTS) for _ in range(hidden)], [0.0] * hidden),
        ([[0.0] * hidden for _ in OUTPUTS], list(outputs)),
    ]


def _written(path: Path, networks: dict[str, list[tuple[list[list[float]], list[float]]]]) -> str:
    path.write_text(learned.networks_json(networks))
    return hashlib.sha256(path.read_bytes()).hexdigest()


@pytest.fixture(scope="module")
def simulator() -> Iterator[Simulator]:
    with Simulator(authorisation=authorisation_file(AUTHORISATION)) as made:
        yield made


@pytest.fixture(scope="module")
def config() -> train.TrainingConfig:
    return train.read_config(CONFIG)


def _short_episode(config: train.TrainingConfig, policy: object, seed: int = 1) -> Episode:
    experiment = config.read_experiment()
    benchmark = experiment_benchmark(experiment)
    built = experiment.model_copy(
        update={
            "conditions": (experiment.conditions[0].model_copy(update={"seed": seed}),),
            "policies": (training.BUILT_WITH,),
        }
    )
    _, episode = next(iter(built.episodes(benchmark)))
    return dataclasses.replace(episode, policy=policy, end_s=SHORT_S)  # type: ignore[arg-type]


# -- what it sets ----------------------------------------------------------------


@pytest.mark.parametrize(
    ("output", "level"),
    [
        (-1.0, 0.0),
        (-3.0, 0.0),
        (1.0, 1.0),
        (2.0, 1.0),
        (0.0, 0.5),
        (0.2, 0.6),
        (0.23, 0.6),
        (0.25, 0.6),
    ],
)
def test_an_output_sets_a_level_rounded_to_its_step(output: float, level: float) -> None:
    assert level_of(output) == level


# -- its networks ------------------------------------------------------------------


def test_a_file_of_networks_reads_back_and_runs_as_its_layers_say(tmp_path: Path) -> None:
    rng = np.random.default_rng(0)
    layers = [
        (rng.normal(size=(5, len(INPUTS))).tolist(), rng.normal(size=5).tolist()),
        (
            rng.normal(size=(len(OUTPUTS), 5)).tolist(),
            (rng.normal(size=len(OUTPUTS)) / 10).tolist(),
        ),
    ]
    sha256 = _written(tmp_path / "networks.json", {"3": layers})
    network = learned.Network(
        learned.read_networks(tmp_path / "networks.json", sha256).networks["3"]
    )
    inputs = rng.normal(size=len(INPUTS))
    hidden = np.tanh(np.asarray(layers[0][0]) @ inputs + np.asarray(layers[0][1]))
    expected = np.clip(np.asarray(layers[1][0]) @ hidden + np.asarray(layers[1][1]), -1.0, 1.0)
    assert np.allclose(network.outputs(inputs), expected, rtol=0.0, atol=1e-12)


def test_a_file_of_networks_is_refused_unless_its_digest_is_its_settings(tmp_path: Path) -> None:
    sha256 = _written(tmp_path / "networks.json", {"0": _constant((0.0, 0.0))})
    settings: dict[str, JsonValue] = {
        "networks": str(tmp_path / "networks.json"),
        "networks_sha256": "0" * 64,
    }
    with pytest.raises(ValueError, match="SHA-256"):
        learned.LearnedPolicy(settings, 0)
    settings["networks_sha256"] = sha256
    with pytest.raises(ValueError, match="seed"):
        learned.LearnedPolicy(settings, None)
    with pytest.raises(ValueError, match="none for seed 1"):
        learned.LearnedPolicy(settings, 1)
    learned.LearnedPolicy(settings, 0)


def test_a_file_of_networks_is_refused_for_other_features_or_layers_that_do_not_chain(
    tmp_path: Path,
) -> None:
    given = json.loads(learned.networks_json({"0": _constant((0.0, 0.0))}))
    other = dict(given, features_version=given["features_version"] + 1)
    with pytest.raises(ValueError, match="features version"):
        learned.Networks.model_validate(other).checked()
    broken = json.loads(json.dumps(given))
    broken["networks"]["0"][1]["weight"] = [[0.0] * 3 for _ in OUTPUTS]
    with pytest.raises(ValueError, match="do not chain"):
        learned.Networks.model_validate(broken).checked()


# -- the policy, run -----------------------------------------------------------------


def test_a_learned_policy_runs_as_any_policy_does(
    simulator: Simulator, config: train.TrainingConfig, tmp_path: Path
) -> None:
    sha256 = _written(tmp_path / "networks.json", {"0": _constant((HEATER_OUTPUT, VENTS_OUTPUT))})
    entry = PolicyEntry(
        factory=train.POLICY_FACTORY,
        settings={"networks": str(tmp_path / "networks.json"), "networks_sha256": sha256},
        files=("networks",),
        seed=0,
    )
    summary = run_episode(simulator, _short_episode(config, entry))
    assert summary.decisions == DECISIONS
    assert summary.policy == learned.LearnedPolicy.identity
    executed = [o for o in summary.outcomes if o.status == OutcomeStatus.EXECUTED]
    assert [
        (o.action.device_id, o.action.level) for o in executed if isinstance(o.action, SetLevel)
    ] == [("heater", 0.6)]


def test_its_training_reads_what_the_policy_reads_through_the_same_runner(
    simulator: Simulator,
    config: train.TrainingConfig,
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The bridge's episode and the policy's, on one condition with the
    same outputs, give the same inputs at every decision."""
    outputs = (HEATER_OUTPUT, 0.0)
    sha256 = _written(tmp_path / "networks.json", {"0": _constant(outputs)})
    read: list[np.ndarray] = []
    original = learned.Network.outputs

    def outputs_of(self: learned.Network, inputs: np.ndarray) -> np.ndarray:
        read.append(inputs.copy())
        return original(self, inputs)

    monkeypatch.setattr(learned.Network, "outputs", outputs_of)
    made = learned.LearnedPolicy(
        {"networks": str(tmp_path / "networks.json"), "networks_sha256": sha256}, 0
    )
    run_episode(simulator, _short_episode(config, made, seed=2))
    simulator.forget()

    experiment = config.read_experiment().model_copy(update={"end_s": SHORT_S})
    episodes = training.TrainingEpisodes(simulator, experiment, reward_scale=1.0)
    stepped = [episodes.start(2)]
    ended = False
    while not ended:
        inputs, _, ended, _ = episodes.step(list(outputs))
        if not ended:
            stepped.append(inputs)
    assert len(read) == len(stepped) == DECISIONS
    for policy_read, trained_on in zip(read, stepped, strict=True):
        assert np.array_equal(policy_read, trained_on)


def test_its_reward_weighs_what_the_priced_score_weighs() -> None:
    weights = training.priced_weights(packaged_benchmark("climate-spring", 1))
    assert weights == {
        "heat": 0.02508,
        "air-temperature-by-day": 0.03,
        "air-temperature-by-night": 0.03,
        "air-humidity": 0.005,
    }


def test_a_training_episode_stopped_early_lets_the_next_start(
    simulator: Simulator, config: train.TrainingConfig
) -> None:
    experiment = config.read_experiment().model_copy(update={"end_s": SHORT_S})
    episodes = training.TrainingEpisodes(simulator, experiment)
    episodes.start(3)
    episodes.step([1.0, -1.0])
    first = episodes.start(4)
    assert first.shape == (len(INPUTS),)
    _, reward, ended, counted = episodes.step([1.0, -1.0])
    assert not ended
    assert set(counted) == {
        "heat",
        "air-temperature-by-day",
        "air-temperature-by-night",
        "air-humidity",
    }
    assert reward == episodes.reward(counted) <= 0.0
    episodes.close()


# -- validation, selection and the held-out experiments ---------------------------


def _runs(tmp_path: Path) -> list[Path]:
    runs = []
    for seed in (0, 1, 2):
        run = tmp_path / f"seed{seed}"
        (run / train.CHECKPOINTS).mkdir(parents=True)
        checkpoints = []
        for steps, heater in ((100, -0.5), (200, 0.5)):
            name = f"steps_{steps}.json"
            sha256 = _written(
                run / train.CHECKPOINTS / name, {str(seed): _constant((heater, -1.0))}
            )
            checkpoints.append({"steps": steps, "file": name, "sha256": sha256})
        (run / train.TRAINING).write_text(json.dumps({"seed": seed, "checkpoints": checkpoints}))
        runs.append(run)
    return runs


def test_the_validation_runs_every_checkpoint_on_the_validation_conditions(
    simulator: Simulator, config: train.TrainingConfig, tmp_path: Path
) -> None:
    experiment = train.validation_experiment(config, _runs(tmp_path))
    benchmark = experiment_benchmark(experiment)
    assert benchmark is not None
    assert departures_from(simulator, experiment, benchmark) == ()
    assert [c.seed for c in experiment.conditions] == list(config.validation_seeds)
    assert [p.seeds for p in experiment.policies] == [(0,), (0,), (1,), (1,), (2,), (2,)]


def test_the_selection_picks_each_seeds_lowest_mean_the_earlier_on_a_tie(
    config: train.TrainingConfig, tmp_path: Path
) -> None:
    experiment = train.validation_experiment(config, _runs(tmp_path))
    results = tmp_path / "validation"
    (results / SCORES).mkdir(parents=True)
    (results / EXPERIMENT_FILE).write_text(experiment.model_dump_json())
    # Per checkpoint, in the file's order: seed 0's later one is lower, seed
    # 1's earlier, and seed 2's two tie.
    means = [1.4, 1.2, 1.1, 1.3, 1.25, 1.25]
    for number, (place, _) in enumerate(experiment.episodes()):
        scores = EpisodeScores(
            record_digest="0" * 64,
            benchmark=None,
            measures=(
                MeasureScored(
                    name=train.PRICED, version=1, digest="0" * 64, value=means[place.policy]
                ),
            ),
            software=software(),
        )
        (results / SCORES / f"{number}.json").write_text(scores.model_dump_json())
    picked = train.select(config, results, tmp_path / "picked")
    selection = json.loads((tmp_path / "picked" / train.SELECTION).read_text())
    assert [
        (row["seed"], row["steps"]) for row in selection["checkpoints"] if row.get("picked")
    ] == [
        (0, 200),
        (1, 100),
        (2, 100),
    ]
    networks = learned.read_networks(picked, hashlib.sha256(picked.read_bytes()).hexdigest())
    assert sorted(networks.networks) == ["0", "1", "2"]


def test_the_held_out_experiments_are_the_sensor_offset_ones_with_the_learned_policy_alone(
    simulator: Simulator, config: train.TrainingConfig, tmp_path: Path
) -> None:
    path = tmp_path / "networks.json"
    sha256 = _written(path, {str(seed): _constant((0.0, -1.0)) for seed in config.policy_seeds})
    made = train.held_out_experiments(config, path)
    assert sorted(made) == ["offset_0.json", "offset_minus_0_5.json", "offset_plus_0_5.json"]
    for name, experiment in made.items():
        base = Experiment.model_validate_json(
            (ROOT / {Path(given).name: given for given in config.held_out}[name]).read_bytes()
        )
        benchmark = experiment_benchmark(experiment)
        assert benchmark is not None
        assert departures_from(simulator, experiment, benchmark) == ()
        assert experiment.conditions == base.conditions
        assert experiment.benchmark == base.benchmark and experiment.layout == base.layout
        (policy,) = experiment.policies
        assert policy.seeds == config.policy_seeds
        assert policy.settings["networks_sha256"] == sha256
    with pytest.raises(ValueError, match="training seeds"):
        _written(path, {"0": _constant((0.0, -1.0))})
        train.held_out_experiments(config, path)


def test_the_networks_held_out_are_those_the_selection_picked(
    config: train.TrainingConfig, monkeypatch: pytest.MonkeyPatch
) -> None:
    """The committed networks are the checkpoints `selection.json` picks, one
    for each training seed, each as its checkpoint's file held it; and the
    committed held-out experiments are what `held-out` writes from them, by
    their path from the root, as the statement's command gives it."""
    monkeypatch.chdir(ROOT)
    stated = CONFIG.parent.relative_to(ROOT)
    networks = stated / "networks.json"
    held = learned.read_networks(networks, hashlib.sha256(networks.read_bytes()).hexdigest())
    selection = json.loads((stated / train.SELECTION).read_text())
    picked = {row["seed"]: row for row in selection["checkpoints"] if row.get("picked")}
    assert sorted(picked) == list(config.policy_seeds)
    for seed, row in picked.items():
        layers = [
            ([list(values) for values in layer.weight], list(layer.bias))
            for layer in held.networks[str(seed)]
        ]
        checkpoint = learned.networks_json({str(seed): layers}).encode()
        assert hashlib.sha256(checkpoint).hexdigest() == row["networks_sha256"]
    for name, experiment in train.held_out_experiments(config, networks).items():
        written = experiment.model_dump_json(indent=1, exclude_defaults=True) + "\n"
        assert (stated / "held_out" / name).read_text() == written


# -- a training stopped, going on --------------------------------------------------

RAN: Final[dict[str, JsonValue]] = {"producer": "greenhouse-sim", "commit": "0" * 40}
LIBRARIES: Final = {"torch": "2.11.0"}
LEARNER: Final = b"the learner, as stable-baselines3 saves it"
CURVE: Final = "#{}\nr,l,t\n-1.0,5,0.1\n"
# What the learning curve gained after the state was kept, played again.
AFTER: Final = "-2.0,5,0.2\n"


def _stopped(out: Path, draws: tuple[dict[str, JsonValue], ...] = ()) -> train._State:
    """A training stopped after keeping its state at 10 steps."""
    (out / train.RESUME).mkdir(parents=True)
    (out / train.RESUME / "steps_10.zip").write_bytes(LEARNER)
    (out / train.MONITOR).write_text(CURVE + AFTER)
    state = train._State(
        state_version=train.STATE_VERSION,
        config_sha256="c" * 64,
        seed=0,
        software=RAN,
        libraries=LIBRARIES,
        steps=10,
        learner="steps_10.zip",
        learner_sha256=hashlib.sha256(LEARNER).hexdigest(),
        draws=draws,
        torch_draws="",
        numpy_draws=train._numpy_draws(),
        python_draws=train._python_draws(),
        next_checkpoint=20,
        checkpoints=(),
        monitor_bytes=len(CURVE),
        wall_s=1.0,
        learner_cpu_s=1.0,
        resumed=(),
    )
    train._written(out / train.RESUME / train.STATE, state.model_dump_json().encode())
    return state


def _resumable(out: Path) -> train._State:
    return train._resumable(out, "c" * 64, 0, RAN, LIBRARIES)


def test_a_stopped_training_goes_on_from_the_state_it_kept_whole(tmp_path: Path) -> None:
    state = _stopped(tmp_path)
    assert _resumable(tmp_path) == state
    assert not list(tmp_path.rglob("*.partial"))


@pytest.mark.parametrize(
    ("change", "refused"),
    [
        (lambda out: (out / train.TRAINING).write_text("{}"), "finished"),
        (lambda out: (out / train.RESUME / train.STATE).unlink(), "no state"),
        (
            lambda out: (out / train.RESUME / "steps_10.zip").write_bytes(b"other"),
            "not the learner",
        ),
        (lambda out: (out / train.MONITOR).write_text(CURVE[:-3]), "lost episodes"),
    ],
)
def test_a_stopped_training_is_refused_unless_left_as_its_state_counts(
    tmp_path: Path, change: object, refused: str
) -> None:
    _stopped(tmp_path)
    assert callable(change)
    change(tmp_path)
    with pytest.raises(ValueError, match=refused):
        _resumable(tmp_path)


@pytest.mark.parametrize(
    ("given", "refused"),
    [
        ({"config_sha256": "d" * 64}, "another training file"),
        ({"seed": 1}, "training seed 0's"),
        ({"ran": RAN | {"commit": "1" * 40}}, "goes on only with what it started with"),
        ({"libraries": {"torch": "2.12.0"}}, "goes on only with what it started with"),
    ],
)
def test_a_stopped_training_goes_on_only_as_it_started(
    tmp_path: Path, given: dict[str, object], refused: str
) -> None:
    _stopped(tmp_path)
    arguments: dict[str, object] = {
        "config_sha256": "c" * 64,
        "seed": 0,
        "ran": RAN,
        "libraries": LIBRARIES,
    } | given
    with pytest.raises(ValueError, match=refused):
        train._resumable(tmp_path, **arguments)  # type: ignore[arg-type]


def test_a_training_stopped_writing_its_summary_goes_on_from_its_state(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    state = _stopped(tmp_path)

    def stopped(descriptor: int) -> None:
        raise OSError("the machine stopped")

    # Stopped with the summary written but not yet onto the disk.
    monkeypatch.setattr(os, "fsync", stopped)
    with pytest.raises(OSError, match="stopped"):
        train._finish(tmp_path, {"steps": 150})
    monkeypatch.undo()
    assert not (tmp_path / train.TRAINING).exists()
    assert _resumable(tmp_path) == state


def test_the_draws_a_state_keeps_draw_again_as_they_drew(tmp_path: Path) -> None:
    # An episode's condition is drawn by gymnasium's generator, PPO's
    # batches by NumPy's own, as stable-baselines3 seeds them.
    episode = np.random.Generator(np.random.PCG64(np.random.SeedSequence(3)))
    episode.integers(1001, 1201, 5)
    np.random.seed(5)
    np.random.random(3)
    state = _stopped(tmp_path, draws=(dict(episode.bit_generator.state),))
    expected = (episode.integers(1001, 1201, 10).tolist(), np.random.random(4).tolist())
    np.random.seed(6)
    kept = _resumable(tmp_path)
    again = np.random.Generator(np.random.PCG64())
    again.bit_generator.state = kept.draws[0]
    train._set_numpy_draws(kept.numpy_draws)
    assert (again.integers(1001, 1201, 10).tolist(), np.random.random(4).tolist()) == expected
    assert state.python_draws == kept.python_draws


@pytest.mark.slow
def test_a_training_stopped_goes_on_as_if_it_had_never_stopped(
    config: train.TrainingConfig, tmp_path: Path
) -> None:
    """Needs the `learning` dependency group: a short training, two
    episodes at once of 25 decisions each, five to a rollout, its state
    kept every fifth rollout; stopped after its last state, before its end,
    and gone on with."""
    pytest.importorskip("stable_baselines3")
    short = tmp_path / "short.json"
    short.write_text(
        config.read_experiment().model_copy(update={"end_s": SHORT_S}).model_dump_json()
    )
    path = tmp_path / "training.json"
    path.write_text(
        config.model_copy(
            update={
                "experiment": str(short),
                "authorisation": str(AUTHORISATION),
                "total_steps": 150,
                "checkpoint_every": 30,
                "ppo": config.ppo.model_copy(
                    update={"n_envs": 2, "n_steps": 5, "batch_size": 10, "n_epochs": 2}
                ),
            }
        ).model_dump_json()
    )
    whole, stopped = tmp_path / "whole", tmp_path / "stopped"
    train.train(path, 0, whole, said=lambda _: None)
    shutil.copytree(whole, stopped)
    (stopped / train.TRAINING).unlink()
    train.train(path, 0, stopped, resume=True, said=lambda _: None)
    never, again = (json.loads((out / train.TRAINING).read_text()) for out in (whole, stopped))
    assert never["resumed"] == [] and [r["steps"] for r in again["resumed"]] == [100]
    assert [(c["steps"], c["sha256"]) for c in again["checkpoints"]] == [
        (c["steps"], c["sha256"]) for c in never["checkpoints"]
    ]
    # The checkpoints after the state, written before the stop and again.
    assert [c.get("before_the_stop") for c in again["checkpoints"]] == [
        None,
        None,
        None,
        "same",
        "same",
    ]

    def curve(out: Path) -> list[list[str]]:
        rows = (out / train.MONITOR).read_text().splitlines()[2:]
        return [[v for at, v in enumerate(row.split(",")) if at != 2] for row in rows]

    assert len(curve(whole)) == 6 and curve(stopped) == curve(whole)
