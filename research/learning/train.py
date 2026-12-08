"""A learned climate policy's training, the validation of its checkpoints,
and the networks it gives (the research priorities' next experiments,
item 4), each as its training's file (`TrainingConfig`) says.

    python -m research.learning.train run CONFIG --seed N --out OUT [--resume]
    python -m research.learning.train validation CONFIG RUN... --out EXPERIMENT
    python -m research.learning.train select CONFIG RESULTS --out OUT
    python -m research.learning.train held-out CONFIG NETWORKS --out DIR

- **`run`** trains one policy, from training seed `N`, with PPO as
  stable-baselines3 implements it, on episodes of the benchmark the file's
  experiment names (`research.learning.episodes`), each on a condition
  drawn from the training seeds, `n_envs` of them at once, each in a
  process of its own. It writes into `OUT`, new or empty: a checkpoint of
  the network every `checkpoint_every` steps, each after PPO's update on
  the rollout that reached them, and at the end, each a file of
  networks as the policy reads it (`checkpoints/steps_<n>.json`, its one
  network under the training seed); each episode's return, length and what
  was counted (`monitor.csv`, the learning curve); and `training.json`: the
  file's digest, the seed, the software and commit that ran it, the
  libraries' versions, the time it took and the checkpoints' digests.
  Each checkpoint's network is checked to give the trained policy's own
  outputs, as stable-baselines3 gives them, on inputs drawn at random,
  before it is written.
- **`run --resume`** goes on with a training its machine stopped, in `OUT`
  as it was left, from the last state the training kept there
  (`resume/`). A training keeps one at every rollout's start at which
  every episode under way has just started, after its update: the learner
  as stable-baselines3 saves it (its networks, its optimiser and its
  counters), where each of the learner's draws, PPO's and each episode's
  condition's, stood, the checkpoints written, the learning curve's length
  and the time taken. It is refused unless the training's file, its seed,
  the software and the libraries are those the training started with.
  The episodes started since are played again from their start, as they
  were played, so the checkpoints and the learning curve are those of the
  training had it never stopped. A checkpoint written again is compared
  with the one written before the stop, and `training.json` says whether
  they were the same, and from which steps the training went on.
- **`validation`** writes the experiment that runs every checkpoint of the
  runs `RUN...` on the file's validation conditions, through the runner,
  as an evaluation runs: `python -m greenhouse_sim.experiment run`.
- **`select`** reads that experiment's results, `RESULTS`, and picks for
  each training seed the checkpoint with the lowest mean priced score over
  the validation conditions, the earlier on a tie. It writes into `OUT` the
  file of the picked networks, one for each training seed
  (`networks.json`), and what each checkpoint scored and which was picked
  (`selection.json`).
- **`held-out`** writes, for each of the file's held-out experiments, the
  same experiment with the learned policy alone in it: the networks file
  `NETWORKS`, by its path and digest, one trial for each training seed. It
  refuses a file that does not hold one network for each.

The libraries it trains with are the `learning` dependency group's (`uv
sync --group learning`), imported only where they are used. The policy it
trains runs without them (`research.learning.policy`).
"""

import argparse
import base64
import hashlib
import io
import json
import os
import random
import sys
import time
from collections import defaultdict
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from importlib.metadata import version
from pathlib import Path
from statistics import fmean
from typing import Annotated, Any, Final, Literal

import numpy as np
from greenhouse_protocol.benchmark import EpisodeScores
from greenhouse_protocol.experiment import Condition
from greenhouse_sim.evaluation.experiment_directory import EXPERIMENT_FILE, SCORES
from greenhouse_sim.experiment.paired import Experiment, ExperimentPolicy
from greenhouse_sim.services.system import software
from pydantic import BaseModel, ConfigDict, Field, JsonValue, PositiveFloat, PositiveInt

from research.learning.features import INPUT_BOUND, INPUTS, OUTPUTS
from research.learning.policy import Network, Networks, networks_json, read_networks

CONFIG_VERSION: Final = 1
POLICY_FACTORY: Final = "research.learning.policy:LearnedPolicy"
VALIDATION_ID: Final = "learning_validation"
HELD_OUT_PREFIX: Final = "learning_held_out_"
PRICED: Final = "priced-score"
CHECKPOINTS: Final = "checkpoints"
MONITOR: Final = "monitor.csv"
TRAINING: Final = "training.json"
NETWORKS: Final = "networks.json"
SELECTION: Final = "selection.json"
RESUME: Final = "resume"
STATE: Final = "state.json"
STATE_VERSION: Final = 1
# What an episode's reset is given, to draw its condition as the stopped
# training drew it.
DRAWS: Final = "draws"
# The libraries a training run names.
LIBRARIES: Final = ("stable-baselines3", "gymnasium", "torch", "numpy")
# A checkpoint's network agrees with the trained policy's outputs to within
# single precision, on this many inputs drawn at random.
AGREE: Final = 1e-5
CHECKED_INPUTS: Final = 64


class PpoSettings(BaseModel):
    """PPO's settings, as stable-baselines3 names them, and its network's
    hidden layers."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    n_envs: PositiveInt
    n_steps: PositiveInt
    batch_size: PositiveInt
    n_epochs: PositiveInt
    learning_rate: PositiveFloat
    gamma: Annotated[float, Field(gt=0.0, le=1.0)]
    gae_lambda: Annotated[float, Field(ge=0.0, le=1.0)]
    clip_range: PositiveFloat
    ent_coef: Annotated[float, Field(ge=0.0)]
    vf_coef: PositiveFloat
    max_grad_norm: PositiveFloat
    log_std_init: float
    hidden: tuple[PositiveInt, ...]


class TrainingConfig(BaseModel):
    """A training's file: see the module. `experiment` is an evaluation's
    file, whose benchmark, scenario, principal and budget the training's
    episodes are; its conditions and policies are not used."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    config_version: Literal[1]
    experiment: str
    authorisation: str
    # The training conditions' seeds, from the first to the last.
    training_seeds: tuple[int, int]
    validation_seeds: tuple[int, ...]
    # The evaluations' files whose benchmarks, layouts and conditions the
    # held-out experiments are.
    held_out: tuple[str, ...]
    policy_seeds: tuple[int, ...]
    decide_every_s: PositiveFloat
    reward_scale: PositiveFloat
    total_steps: PositiveInt
    checkpoint_every: PositiveInt
    ppo: PpoSettings

    def read_experiment(self) -> Experiment:
        return Experiment.model_validate_json(Path(self.experiment).read_bytes())


def read_config(path: Path) -> TrainingConfig:
    return TrainingConfig.model_validate_json(path.read_bytes())


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# -- run ---------------------------------------------------------------------


def _environment(config_path: Path) -> Any:
    """The gymnasium environment of the training's episodes, its class made
    where gymnasium is imported."""
    import gymnasium
    from greenhouse_sim.services.gateway import authorisation_file
    from greenhouse_sim.services.simulator import Simulator

    from research.learning.episodes import TrainingEpisodes

    class ClimateEnv(gymnasium.Env):  # type: ignore[misc,unused-ignore]
        """One of the training's episodes at a time, each on a condition
        drawn from its seed."""

        def __init__(self) -> None:
            self.config = read_config(config_path)
            self.observation_space = gymnasium.spaces.Box(
                -INPUT_BOUND, INPUT_BOUND, (len(INPUTS),), np.float32
            )
            self.action_space = gymnasium.spaces.Box(-1.0, 1.0, (len(OUTPUTS),), np.float32)
            self._episodes: TrainingEpisodes | None = None
            self._counted: dict[str, float] = defaultdict(float)

        def _started(self) -> TrainingEpisodes:
            if self._episodes is None:
                self._simulator = Simulator(
                    authorisation=authorisation_file(Path(self.config.authorisation))
                )
                self._episodes = TrainingEpisodes(
                    self._simulator,
                    self.config.read_experiment(),
                    decide_every_s=self.config.decide_every_s,
                    reward_scale=self.config.reward_scale,
                )
            return self._episodes

        def reset(
            self, *, seed: int | None = None, options: dict[str, Any] | None = None
        ) -> tuple[Any, dict[str, Any]]:
            super().reset(seed=seed)
            if options and DRAWS in options:
                # A training going on from a state: its draws as they stood
                # when this episode drew its condition before the stop.
                self.np_random.bit_generator.state = options[DRAWS]
            # Where the draws stand before this episode's, kept with a state.
            self.draws = self.np_random.bit_generator.state
            first, last = self.config.training_seeds
            condition = int(self.np_random.integers(first, last + 1))
            self._counted = defaultdict(float)
            inputs = self._started().start(condition)
            return inputs.astype(np.float32), {"condition": condition}

        def step(self, action: Any) -> tuple[Any, float, bool, bool, dict[str, Any]]:
            assert self._episodes is not None
            inputs, reward, ended, counted = self._episodes.step(
                [float(output) for output in action]
            )
            for key, value in counted.items():
                self._counted[key] += value
            info: dict[str, Any] = dict(self._counted) if ended else {}
            return inputs.astype(np.float32), reward, False, ended, info

        def close(self) -> None:
            if self._episodes is not None:
                self._episodes.close()
                self._simulator.close()
                self._episodes = None

    return ClimateEnv


def network_of(model: Any) -> list[tuple[list[list[float]], list[float]]]:
    """The trained policy's network, as the policy runs it: its hidden
    layers, `tanh` after each, and the layer that gives its outputs' means."""
    import torch

    layers: list[tuple[list[list[float]], list[float]]] = []
    for module in model.policy.mlp_extractor.policy_net:
        if isinstance(module, torch.nn.Linear):
            layers.append(_layer(module))
        elif not isinstance(module, torch.nn.Tanh):
            raise ValueError(f"the network has a {type(module).__name__}, not tanh between layers")
    layers.append(_layer(model.policy.action_net))
    return layers


def _layer(module: Any) -> tuple[list[list[float]], list[float]]:
    weight = module.weight.detach().double().numpy()
    bias = module.bias.detach().double().numpy()
    return weight.tolist(), bias.tolist()


def _checked(model: Any, layers: list[tuple[list[list[float]], list[float]]], seed: int) -> None:
    """Refuses a network that does not give the trained policy's outputs."""
    file = Networks.model_validate_json(networks_json({str(seed): layers})).checked()
    network = Network(file.networks[str(seed)])
    drawn = np.random.default_rng(seed).uniform(-2.0, 2.0, (CHECKED_INPUTS, len(INPUTS)))
    for inputs in drawn:
        given, _ = model.predict(inputs.astype(np.float32), deterministic=True)
        ours = network.outputs(inputs)
        if not np.allclose(ours, given, atol=AGREE):
            raise ValueError(f"the exported network gives {ours}, the trained policy {given}")


class _State(BaseModel):
    """The state a training goes on from: see the module. `draws` holds,
    for each environment, where its draws stood before its episode under
    way drew its condition; the learner's, PPO's and Python's draws are the
    processes' own."""

    model_config = ConfigDict(frozen=True, extra="forbid")

    state_version: Literal[1]
    config_sha256: str
    seed: int
    software: dict[str, JsonValue]
    libraries: dict[str, str]
    steps: int
    learner: str
    learner_sha256: str
    draws: tuple[dict[str, JsonValue], ...]
    torch_draws: str
    numpy_draws: JsonValue
    python_draws: JsonValue
    next_checkpoint: int
    checkpoints: tuple[dict[str, JsonValue], ...]
    monitor_bytes: int
    wall_s: float
    learner_cpu_s: float
    resumed: tuple[dict[str, JsonValue], ...]


def _written(path: Path, data: bytes) -> None:
    """Writes `data` at `path` whole or not at all, and onto the disk
    before it returns: a machine stopped finds the file as it was before or
    as it is after."""
    partial = path.with_name(path.name + ".partial")
    with partial.open("wb") as file:
        file.write(data)
        file.flush()
        os.fsync(file.fileno())
    os.replace(partial, path)
    directory = os.open(path.parent, os.O_RDONLY)
    try:
        os.fsync(directory)
    finally:
        os.close(directory)


def _numpy_draws() -> JsonValue:
    """Where NumPy's own draws stand, which PPO's batches draw from."""
    name, keys, position, has_gauss, gauss = np.random.get_state()
    return [name, keys.tolist(), position, has_gauss, gauss]


def _set_numpy_draws(state: Any) -> None:
    name, keys, position, has_gauss, gauss = state
    np.random.set_state((name, np.asarray(keys, dtype=np.uint32), position, has_gauss, gauss))


def _python_draws() -> JsonValue:
    version_, keys, gauss = random.getstate()
    return [version_, list(keys), gauss]


def _set_python_draws(state: Any) -> None:
    version_, keys, gauss = state
    random.setstate((version_, tuple(keys), gauss))


def _resumable(
    out: Path,
    config_sha256: str,
    seed: int,
    ran: dict[str, JsonValue],
    libraries: dict[str, str],
) -> _State:
    """The state the training in `out` goes on from, refused for a training
    finished, one that kept none, or one started with another file, seed,
    software or libraries, or whose learner or learning curve is not as
    its state counts them."""
    if (out / TRAINING).exists():
        raise ValueError(f"{out} holds a finished training")
    path = out / RESUME / STATE
    if not path.exists():
        raise ValueError(f"{out} kept no state to go on from: the training is run from its start")
    state = _State.model_validate_json(path.read_bytes())
    if state.config_sha256 != config_sha256:
        raise ValueError(f"{out} was trained from another training file")
    if state.seed != seed:
        raise ValueError(f"{out} is training seed {state.seed}'s, not {seed}'s")
    if state.software != ran or state.libraries != libraries:
        raise ValueError(
            f"{out} was trained with {state.software} and {state.libraries},"
            f" not {ran} and {libraries}: it goes on only with what it started with"
        )
    learner = out / RESUME / state.learner
    if not learner.exists() or _sha256(learner) != state.learner_sha256:
        raise ValueError(f"{learner} is not the learner its state kept")
    monitor = out / MONITOR
    if not monitor.exists() or monitor.stat().st_size < state.monitor_bytes:
        raise ValueError(f"{monitor} lost episodes its state counts")
    return state


def train(
    config_path: Path,
    seed: int,
    out: Path,
    *,
    resume: bool = False,
    said: Callable[[str], None] = print,
) -> Path:
    """Trains the policy of training seed `seed` into `out`, or goes on
    with its training there from the state it kept: see the module."""
    import torch
    from stable_baselines3 import PPO
    from stable_baselines3.common.callbacks import BaseCallback
    from stable_baselines3.common.monitor import ResultsWriter
    from stable_baselines3.common.vec_env import SubprocVecEnv, VecMonitor

    config = read_config(config_path)
    if seed not in config.policy_seeds:
        raise ValueError(
            f"seed {seed} is not one of the file's training seeds {config.policy_seeds}"
        )
    config_sha256 = _sha256(config_path)
    ran: dict[str, JsonValue] = software().model_dump(mode="json")
    libraries = {name: version(name) for name in LIBRARIES}
    counted = tuple(_counted_keys(config))
    state: _State | None = None
    if resume:
        state = _resumable(out, config_sha256, seed, ran, libraries)
    else:
        if out.exists() and any(out.iterdir()):
            raise ValueError(f"{out} holds files already: a training is written where none are")
        (out / CHECKPOINTS).mkdir(parents=True)
        (out / RESUME).mkdir()
    torch.set_num_threads(1)
    environment = _environment(config_path.absolute())
    ppo = config.ppo
    venv = VecMonitor(
        SubprocVecEnv([environment for _ in range(ppo.n_envs)], start_method="spawn"),
        filename=None if state is not None else str(out / MONITOR),
        info_keywords=counted,
    )
    # The learner, typed loosely, as where stable-baselines3 is not installed.
    model: Any
    if state is None:
        model = PPO(
            "MlpPolicy",
            venv,
            n_steps=ppo.n_steps,
            batch_size=ppo.batch_size,
            n_epochs=ppo.n_epochs,
            learning_rate=ppo.learning_rate,
            gamma=ppo.gamma,
            gae_lambda=ppo.gae_lambda,
            clip_range=ppo.clip_range,
            ent_coef=ppo.ent_coef,
            vf_coef=ppo.vf_coef,
            max_grad_norm=ppo.max_grad_norm,
            policy_kwargs={
                "net_arch": {"pi": list(ppo.hidden), "vf": list(ppo.hidden)},
                "activation_fn": torch.nn.Tanh,
                "log_std_init": ppo.log_std_init,
            },
            seed=seed,
            device="cpu",
            verbose=0,
        )
        checkpoints: list[dict[str, JsonValue]] = []
        resumed: list[dict[str, JsonValue]] = []
        next_checkpoint, kept = config.checkpoint_every, 0
        wall_before, cpu_before = 0.0, 0.0
    else:
        # The learning curve as it stood at the state, then appended to,
        # its times going on from the time the training had taken.
        os.truncate(out / MONITOR, state.monitor_bytes)
        venv.results_writer = ResultsWriter(
            str(out / MONITOR), extra_keys=counted, override_existing=False
        )
        venv.t_start = time.time() - state.wall_s
        # Its last readings kept (not reset), to be compared with the
        # episodes' under way, started again.
        model = PPO.load(out / RESUME / state.learner, env=venv, device="cpu", force_reset=False)
        venv.set_options([{DRAWS: draws} for draws in state.draws])
        first: Any = venv.reset()
        if not np.array_equal(first, model._last_obs):
            raise ValueError("the episodes under way do not start again as they started")
        model._last_obs = first
        torch.set_rng_state(
            torch.frombuffer(bytearray(base64.b64decode(state.torch_draws)), dtype=torch.uint8)
        )
        _set_numpy_draws(state.numpy_draws)
        _set_python_draws(state.python_draws)
        checkpoints = [dict(checkpoint) for checkpoint in state.checkpoints]
        resumed = [
            *state.resumed,
            {"steps": state.steps, "at": datetime.now(UTC).isoformat(timespec="seconds")},
        ]
        next_checkpoint, kept = state.next_checkpoint, state.steps
        wall_before, cpu_before = state.wall_s, state.learner_cpu_s
        said(f"seed {seed}: going on from {state.steps} steps")
    started, cpu = time.time(), time.process_time()

    def taken() -> tuple[float, float]:
        return wall_before + time.time() - started, cpu_before + time.process_time() - cpu

    def save(steps: int) -> None:
        layers = network_of(model)
        _checked(model, layers, seed)
        path = out / CHECKPOINTS / f"steps_{steps}.json"
        written = networks_json({str(seed): layers}).encode()
        checkpoint: dict[str, JsonValue] = {
            "steps": steps,
            "file": path.name,
            "sha256": hashlib.sha256(written).hexdigest(),
        }
        if path.exists():
            # Written before a stop, by the steps played again since.
            same = _sha256(path) == checkpoint["sha256"]
            checkpoint["before_the_stop"] = "same" if same else "different"
        _written(path, written)
        checkpoints.append(checkpoint)
        said(f"seed {seed}: checkpoint at {steps} steps")

    def keep(steps: int, next_checkpoint: int) -> None:
        learner = io.BytesIO()
        model.save(learner)
        name = f"steps_{steps}.zip"
        _written(out / RESUME / name, learner.getvalue())
        writer = venv.results_writer
        assert writer is not None
        writer.file_handler.flush()
        os.fsync(writer.file_handler.fileno())
        wall_s, learner_cpu_s = taken()
        kept_state = _State(
            state_version=STATE_VERSION,
            config_sha256=config_sha256,
            seed=seed,
            software=ran,
            libraries=libraries,
            steps=steps,
            learner=name,
            learner_sha256=hashlib.sha256(learner.getvalue()).hexdigest(),
            draws=tuple(venv.get_attr("draws")),
            torch_draws=base64.b64encode(torch.get_rng_state().numpy().tobytes()).decode(),
            numpy_draws=_numpy_draws(),
            python_draws=_python_draws(),
            next_checkpoint=next_checkpoint,
            checkpoints=tuple(checkpoints),
            monitor_bytes=(out / MONITOR).stat().st_size,
            wall_s=wall_s,
            learner_cpu_s=learner_cpu_s,
            resumed=tuple(resumed),
        )
        _written(out / RESUME / STATE, kept_state.model_dump_json(indent=1).encode())
        for earlier in (out / RESUME).glob("steps_*.zip"):
            if earlier.name != name:
                earlier.unlink()

    class Checkpoints(BaseCallback):  # type: ignore[misc,unused-ignore]
        """As a rollout starts: a checkpoint, once `checkpoint_every` more
        decisions have been taken, after PPO's update on the rollout before,
        so that a checkpoint's network has learned from every decision its
        steps count; then the state, when every episode under way has just
        started."""

        def __init__(self) -> None:
            super().__init__()
            self.next = next_checkpoint
            self.kept = kept

        def _on_rollout_start(self) -> None:
            steps = int(self.model.num_timesteps)
            if steps >= self.next:
                save(steps)
                while self.next <= steps:
                    self.next += config.checkpoint_every
            if steps > self.kept and all(model._last_episode_starts):
                keep(steps, self.next)
                self.kept = steps

        def _on_step(self) -> bool:
            return True

    model.learn(
        total_timesteps=config.total_steps - model.num_timesteps,
        callback=Checkpoints(),
        reset_num_timesteps=state is None,
    )
    # The last: after the last rollout's update, which no rollout follows.
    save(model.num_timesteps)
    venv.close()
    wall_s, learner_cpu_s = taken()
    summary: dict[str, object] = {
        "config": str(config_path),
        "config_sha256": config_sha256,
        "seed": seed,
        "steps": model.num_timesteps,
        "wall_s": round(wall_s, 1),
        "learner_cpu_s": round(learner_cpu_s, 1),
        "software": ran,
        "libraries": libraries,
        "resumed": resumed,
        "checkpoints": checkpoints,
    }
    return _finish(out, summary)


def _finish(out: Path, summary: dict[str, object]) -> Path:
    """Writes the training's summary, `training.json`, whole: the mark
    that it has finished, so that a run stopped while writing it is not
    taken for finished, and goes on from its state."""
    _written(out / TRAINING, (json.dumps(summary, indent=1) + "\n").encode())
    return out / TRAINING


def _counted_keys(config: TrainingConfig) -> list[str]:
    from greenhouse_sim.experiment.paired import experiment_benchmark

    from research.learning.episodes import priced_weights

    benchmark = experiment_benchmark(config.read_experiment())
    assert benchmark is not None
    return sorted(priced_weights(benchmark))


# -- validation and selection ------------------------------------------------


class _Checkpoint(BaseModel):
    model_config = ConfigDict(frozen=True, extra="forbid")

    seed: int
    steps: int
    path: str
    sha256: str


def _checkpoints(runs: Sequence[Path]) -> list[_Checkpoint]:
    found = []
    for run in runs:
        summary = json.loads((run / TRAINING).read_text())
        for checkpoint in summary["checkpoints"]:
            path = (run / CHECKPOINTS / checkpoint["file"]).absolute()
            if _sha256(path) != checkpoint["sha256"]:
                raise ValueError(f"{path} is not the checkpoint its training wrote")
            found.append(
                _Checkpoint(
                    seed=summary["seed"],
                    steps=checkpoint["steps"],
                    path=str(path),
                    sha256=checkpoint["sha256"],
                )
            )
    return found


def validation_experiment(config: TrainingConfig, runs: Sequence[Path]) -> Experiment:
    """The experiment that runs every checkpoint of `runs` on the validation
    conditions: see the module."""
    base = config.read_experiment()
    policies = tuple(
        ExperimentPolicy(
            factory=POLICY_FACTORY,
            settings={
                "networks": checkpoint.path,
                "networks_sha256": checkpoint.sha256,
                "decide_every_s": config.decide_every_s,
            },
            files=("networks",),
            seeds=(checkpoint.seed,),
        )
        for checkpoint in _checkpoints(runs)
    )
    return Experiment.model_validate(
        base.model_dump()
        | {
            "experiment_id": VALIDATION_ID,
            "conditions": [Condition(seed=seed).model_dump() for seed in config.validation_seeds],
            "policies": [policy.model_dump() for policy in policies],
            "keep_deliveries": [],
        }
    )


def select(config: TrainingConfig, results: Path, out: Path) -> Path:
    """Picks each training seed's checkpoint from the validation's results,
    and writes the networks picked: see the module."""
    experiment = Experiment.model_validate_json((results / EXPERIMENT_FILE).read_bytes())
    if set(experiment.policies[0].settings) != {"networks", "networks_sha256", "decide_every_s"}:
        raise ValueError(f"{results} is not a validation of a learned policy's checkpoints")
    scores: dict[int, list[float]] = defaultdict(list)
    for number, (place, _) in enumerate(experiment.episodes()):
        scored = EpisodeScores.model_validate_json(
            (results / SCORES / f"{number}.json").read_bytes()
        )
        (priced,) = [m for m in scored.measures if m.name == PRICED and m.of is None]
        if not isinstance(priced.value, float):
            raise ValueError(f"episode {number}'s priced score is not comparable")
        scores[place.policy].append(priced.value)
    rows = []
    paths: dict[int, Path] = {}
    for at, policy in enumerate(experiment.policies):
        (seed,) = policy.seeds
        if len(scores[at]) != len(config.validation_seeds):
            raise ValueError(f"checkpoint {at} has {len(scores[at])} validation scores")
        rows.append(
            {
                "seed": seed,
                "steps": _steps(str(policy.settings["networks"])),
                "networks_sha256": policy.settings["networks_sha256"],
                "priced_scores": scores[at],
                "mean": fmean(scores[at]),
            }
        )
        paths[at] = Path(str(policy.settings["networks"]))
    picked: dict[str, list[tuple[list[list[float]], list[float]]]] = {}
    for seed in config.policy_seeds:
        own = [at for at, row in enumerate(rows) if row["seed"] == seed]
        if not own:
            raise ValueError(f"the validation has no checkpoint of training seed {seed}")
        at = min(own, key=lambda at: (rows[at]["mean"], rows[at]["steps"]))
        best = rows[at]
        best["picked"] = True
        network = read_networks(paths[at], str(best["networks_sha256"]))
        picked[str(seed)] = [
            ([list(row) for row in layer.weight], list(layer.bias))
            for layer in network.networks[str(seed)]
        ]
    out.mkdir(parents=True, exist_ok=True)
    (out / NETWORKS).write_text(networks_json(picked))
    (out / SELECTION).write_text(json.dumps({"checkpoints": rows}, indent=1) + "\n")
    return out / NETWORKS


def _steps(path: str) -> int:
    return int(Path(path).stem.removeprefix("steps_"))


def held_out_experiments(config: TrainingConfig, networks: Path) -> dict[str, Experiment]:
    """The held-out experiments of `networks`, by their files' names: see
    the module."""
    sha256 = _sha256(networks)
    held = read_networks(networks, sha256)
    if sorted(held.networks) != sorted(str(seed) for seed in config.policy_seeds):
        raise ValueError(
            f"{networks} holds networks for seeds {sorted(held.networks)},"
            f" not the training seeds {list(config.policy_seeds)}"
        )
    learned = ExperimentPolicy(
        factory=POLICY_FACTORY,
        settings={
            "networks": str(networks),
            "networks_sha256": sha256,
            "decide_every_s": config.decide_every_s,
        },
        files=("networks",),
        seeds=config.policy_seeds,
    )
    made = {}
    for given in config.held_out:
        path = Path(given)
        base = Experiment.model_validate_json(path.read_bytes())
        made[path.name] = Experiment.model_validate(
            base.model_dump()
            | {
                "experiment_id": f"{HELD_OUT_PREFIX}{path.stem.removeprefix('offset_')}",
                "policies": [learned.model_dump()],
                "keep_deliveries": [],
            }
        )
    return made


# -- the command ---------------------------------------------------------------


def main(argv: Sequence[str] | None = None, *, said: Callable[[str], None] = print) -> int:
    parser = argparse.ArgumentParser(
        prog="python -m research.learning.train",
        description="Train a learned climate policy, validate its checkpoints, pick its networks.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    run = commands.add_parser("run", help="train one policy from a training seed")
    run.add_argument("config", type=Path)
    run.add_argument("--seed", type=int, required=True)
    run.add_argument("--out", type=Path, required=True)
    run.add_argument(
        "--resume", action="store_true", help="go on from the state a stopped training kept in OUT"
    )
    validation = commands.add_parser("validation", help="write the checkpoints' validation")
    validation.add_argument("config", type=Path)
    validation.add_argument("runs", type=Path, nargs="+")
    validation.add_argument("--out", type=Path, required=True, help="the experiment's file")
    picked = commands.add_parser("select", help="pick each training seed's checkpoint")
    picked.add_argument("config", type=Path)
    picked.add_argument("results", type=Path, help="the validation's directory, as run writes it")
    picked.add_argument("--out", type=Path, required=True)
    held = commands.add_parser("held-out", help="write the held-out experiments of the networks")
    held.add_argument("config", type=Path)
    held.add_argument("networks", type=Path, help="the networks picked, by a path from the root")
    held.add_argument("--out", type=Path, required=True, help="a directory")
    args = parser.parse_args(argv)
    config = read_config(args.config)
    if args.command == "run":
        said(str(train(args.config, args.seed, args.out, resume=args.resume, said=said)))
    elif args.command == "validation":
        experiment = validation_experiment(config, args.runs)
        args.out.write_text(experiment.model_dump_json(indent=1, exclude_defaults=True) + "\n")
        said(str(args.out))
    elif args.command == "select":
        said(str(select(config, args.results, args.out)))
    else:
        args.out.mkdir(parents=True, exist_ok=True)
        for name, experiment in held_out_experiments(config, args.networks).items():
            (args.out / name).write_text(
                experiment.model_dump_json(indent=1, exclude_defaults=True) + "\n"
            )
            said(str(args.out / name))
    return 0


if __name__ == "__main__":
    sys.exit(main())
