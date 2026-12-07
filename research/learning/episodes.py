"""A learned climate policy's training episodes: each an episode of a
benchmark run by its runner (`greenhouse_sim.experiment.run_episode`), as
any policy's is, stepped from outside, one decision at a time (the research
priorities' next experiments, item 4).

The runner plays the episode in a thread of its own. At each decision its
policy, a bridge, reads its delivery as the learned policy does
(`research.learning.features`), hands what it read to the learner and
waits for the learner's outputs, which it sets as the learned policy sets
them. There is no second simulator: what the learner steps is the
benchmark's run, its house, sensors, cadence and goals. Two things differ
from an evaluation, and only in training:

- **No compute budget:** a decision waits for the learner however long it
  takes, its updates included, where an evaluation's has the benchmark's
  10 s.
- **A reward:** after each decision but the first, what the benchmark's
  priced score weighs, as the policy's sensors read it and its meter counts
  it since the decision before (`Readings.read`), at the benchmark's
  prices, negated and scaled by `reward_scale`. Its sum over an episode is
  the priced score as the sensors read it, from the run's start rather than
  after its warm-up; never the evaluator's, which reads the house's air
  itself. The runner decides through the episode's end but not at the
  run's, and gives a policy nothing after its last decision: on the
  benchmark's seven days, the last five minutes' readings and the meter's
  last hour, counted at the run's end, reach no policy, and training
  counts neither. The policy's inputs do not tell that hour from the same
  hour on any other day, so nothing in training rewards treating it
  otherwise; the evaluator scores the whole window.

An episode stopped before its end, by a new one or by `close`, stops its
runner at its next decision.
"""

import dataclasses
import queue
import threading
from collections.abc import Sequence
from datetime import datetime
from typing import Final

import numpy as np
from greenhouse_protocol.benchmark import Benchmark, FromMeasures, packaged_measure
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, PolicyIdentity
from greenhouse_protocol.experiment import Condition
from greenhouse_sim.experiment import Episode, run_episode
from greenhouse_sim.experiment.paired import Experiment, ExperimentPolicy, experiment_benchmark
from greenhouse_sim.services.simulator import Simulator
from numpy.typing import NDArray

from research.learning.features import HEAT_COUNTED, Levels, Readings
from research.learning.policy import DECIDE_EVERY_S

# The measure of heat a priced score weighs: counted as the meter counts it.
HEAT_MEASURE: Final = "heat-given"
# The entry an episode is built with, its policy then replaced by the bridge.
BUILT_WITH: Final = ExperimentPolicy(factory="research.learning.policy:LearnedPolicy")
# How long the learner waits for the runner's next decision, at most.
WAIT_S: Final = 600.0


class _Stopped(Exception):
    """The episode was stopped from outside before its end."""


_STOP: Final = object()


def priced_weights(benchmark: Benchmark) -> dict[str, float]:
    """What the benchmark's priced score weighs, by what `Readings.read`
    counts: the heat, and each goal's excess by the goal's id, each at its
    price."""
    prices = benchmark.price_values()
    for named in benchmark.measures:
        definition = packaged_measure(named.measure.name, named.measure.version)
        if not isinstance(definition.source, FromMeasures):
            continue
        weights = {}
        for term in definition.source.terms:
            weighed = packaged_measure(term.measure.name, term.measure.version)
            if weighed.name == HEAT_MEASURE:
                weights[HEAT_COUNTED] = prices[term.price]
            elif weighed.goal is not None:
                weights[weighed.goal] = prices[term.price]
            else:
                raise ValueError(f"the priced score weighs {weighed.name!r}, which is not counted")
        return weights
    raise ValueError(f"benchmark {benchmark.name!r} states no priced score")


class _Bridge:
    """The policy the runner plays in training: see the module."""

    identity: Final = PolicyIdentity(name="learned_climate_policy_training", version="1")

    def __init__(
        self,
        decide_every_s: float,
        readings_every_s: float,
        to_learner: queue.Queue[tuple[object, ...]],
        from_learner: queue.Queue[object],
    ) -> None:
        self._every = decide_every_s
        self._readings_every = readings_every_s
        self._to_learner = to_learner
        self._from_learner = from_learner

    @property
    def decide_every_s(self) -> float:
        return self._every

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._readings = Readings(context, self._readings_every)
        self._levels = Levels(context)

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        counted = self._readings.read(at, delivered.observations)
        self._to_learner.put(("decide", self._readings.inputs(self._levels.levels), counted))
        outputs = self._from_learner.get()
        if outputs is _STOP:
            raise _Stopped
        assert isinstance(outputs, list)
        return self._levels.decide(outputs)

    def stop(self) -> None:
        pass


class TrainingEpisodes:
    """A benchmark's episodes, stepped by a learner: see the module.
    `experiment` names the benchmark, its scenario, principal, layout and
    budget, as an evaluation's file does; its conditions and policies are
    not used."""

    def __init__(
        self,
        simulator: Simulator,
        experiment: Experiment,
        *,
        decide_every_s: float = DECIDE_EVERY_S,
        reward_scale: float = 1.0,
    ) -> None:
        benchmark = experiment_benchmark(experiment)
        if benchmark is None:
            raise ValueError("a learned policy trains on a benchmark: the experiment names none")
        self._simulator = simulator
        self._experiment = experiment
        self._benchmark = benchmark
        self._weights = priced_weights(benchmark)
        self._every = decide_every_s
        self._scale = reward_scale
        self._thread: threading.Thread | None = None
        self._inputs: NDArray[np.float64] | None = None

    def start(self, seed: int) -> NDArray[np.float64]:
        """Starts an episode on the condition of `seed`, stopping any
        still running, and gives what the policy reads at its first
        decision."""
        self.close()
        self._to_learner: queue.Queue[tuple[object, ...]] = queue.Queue()
        self._from_learner: queue.Queue[object] = queue.Queue()
        bridge = _Bridge(
            self._every,
            self._benchmark.episodes.observations_every_s,
            self._to_learner,
            self._from_learner,
        )
        built = self._experiment.model_copy(
            update={
                "conditions": (Condition(seed=seed),),
                "policies": (BUILT_WITH,),
                "keep_deliveries": (),
            }
        )
        _, episode = next(iter(built.episodes(self._benchmark)))
        episode = dataclasses.replace(episode, policy=bridge, compute_budget_s=None)
        self._thread = threading.Thread(target=self._play, args=(episode,), daemon=True)
        self._thread.start()
        kind, *given = self._next()
        if kind != "decide":
            raise RuntimeError(f"the episode ended before its first decision: {kind}")
        inputs, _ = given
        assert isinstance(inputs, np.ndarray)
        self._inputs = inputs
        return inputs

    def step(
        self, outputs: Sequence[float]
    ) -> tuple[NDArray[np.float64], float, bool, dict[str, float]]:
        """Sets the outputs at the decision the episode waits at, and plays
        it to the next: what the policy then reads, the reward, whether the
        episode has ended, and what was counted."""
        if self._thread is None or self._inputs is None:
            raise RuntimeError("no episode is running: start one")
        self._from_learner.put([float(output) for output in outputs])
        kind, *given = self._next()
        if kind == "end":
            last = self._inputs
            self._finish()
            return last, 0.0, True, {}
        inputs, counted = given
        assert isinstance(inputs, np.ndarray) and isinstance(counted, dict)
        self._inputs = inputs
        return inputs, self.reward(counted), False, counted

    def reward(self, counted: dict[str, float]) -> float:
        """The reward for what was counted: see the module."""
        return -self._scale * sum(self._weights[key] * value for key, value in counted.items())

    def close(self) -> None:
        """Stops the episode running, if any, and lets go of what its run
        kept."""
        if self._thread is not None and self._thread.is_alive():
            self._from_learner.put(_STOP)
            self._next()
        self._finish()

    def _finish(self) -> None:
        if self._thread is not None:
            self._thread.join()
            self._thread = None
        self._inputs = None
        self._simulator.forget()

    def _play(self, episode: Episode) -> None:
        try:
            run_episode(self._simulator, episode)
        except _Stopped:
            self._to_learner.put(("stopped",))
        except BaseException as error:  # handed to the learner, which raises it
            self._to_learner.put(("failed", error))
        else:
            self._to_learner.put(("end",))

    def _next(self) -> tuple[object, ...]:
        message = self._to_learner.get(timeout=WAIT_S)
        if message[0] == "failed":
            self._finish()
            error = message[1]
            assert isinstance(error, BaseException)
            raise RuntimeError("the training episode failed") from error
        return message
