"""A learned climate policy's training, the validation of its checkpoints,
and the networks it gives (the research priorities' next experiments,
item 4), each as its training's file (`TrainingConfig`) says.

    python -m research.learning.train run CONFIG --seed N --out OUT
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
import hashlib
import json
import sys
import time
from collections import defaultdict
from collections.abc import Callable, Sequence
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
from pydantic import BaseModel, ConfigDict, Field, PositiveFloat, PositiveInt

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


def train(config_path: Path, seed: int, out: Path, *, said: Callable[[str], None] = print) -> Path:
    """Trains the policy of training seed `seed` into `out`: see the module."""
    import torch
    from stable_baselines3 import PPO
    from stable_baselines3.common.callbacks import BaseCallback
    from stable_baselines3.common.vec_env import SubprocVecEnv, VecMonitor

    config = read_config(config_path)
    if seed not in config.policy_seeds:
        raise ValueError(
            f"seed {seed} is not one of the file's training seeds {config.policy_seeds}"
        )
    if out.exists() and any(out.iterdir()):
        raise ValueError(f"{out} holds files already: a training is written where none are")
    (out / CHECKPOINTS).mkdir(parents=True)
    torch.set_num_threads(1)
    environment = _environment(config_path.absolute())
    ppo = config.ppo
    venv = VecMonitor(
        SubprocVecEnv([environment for _ in range(ppo.n_envs)], start_method="spawn"),
        filename=str(out / MONITOR),
        info_keywords=tuple(_counted_keys(config)),
    )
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
    checkpoints: list[dict[str, object]] = []

    def save(steps: int) -> None:
        layers = network_of(model)
        _checked(model, layers, seed)
        path = out / CHECKPOINTS / f"steps_{steps}.json"
        path.write_text(networks_json({str(seed): layers}))
        checkpoints.append({"steps": steps, "file": path.name, "sha256": _sha256(path)})
        said(f"seed {seed}: checkpoint at {steps} steps")

    class Checkpoints(BaseCallback):  # type: ignore[misc,unused-ignore]
        """A checkpoint as a rollout starts, once `checkpoint_every` more
        decisions have been taken: after PPO's update on the rollout before,
        so that a checkpoint's network has learned from every decision its
        steps count."""

        def __init__(self) -> None:
            super().__init__()
            self.next = config.checkpoint_every

        def _on_rollout_start(self) -> None:
            steps = int(self.model.num_timesteps)
            if steps >= self.next:
                save(steps)
                while self.next <= steps:
                    self.next += config.checkpoint_every

        def _on_step(self) -> bool:
            return True

    started, cpu = time.time(), time.process_time()
    model.learn(total_timesteps=config.total_steps, callback=Checkpoints())
    # The last: after the last rollout's update, which no rollout follows.
    save(model.num_timesteps)
    venv.close()
    summary = {
        "config": str(config_path),
        "config_sha256": _sha256(config_path),
        "seed": seed,
        "steps": model.num_timesteps,
        "wall_s": round(time.time() - started, 1),
        "learner_cpu_s": round(time.process_time() - cpu, 1),
        "software": software().model_dump(mode="json"),
        "libraries": {name: version(name) for name in LIBRARIES},
        "checkpoints": checkpoints,
    }
    (out / TRAINING).write_text(json.dumps(summary, indent=1) + "\n")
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
        said(str(train(args.config, args.seed, args.out, said=said)))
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
