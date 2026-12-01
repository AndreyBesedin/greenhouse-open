"""The statistics of a comparison of policies on a benchmark (P25.10), on
plain numbers, so that each can be worked out by hand.

- **A stochastic policy's seeds** on one condition are averaged, and their
  spread given: the sample standard deviation, and the lowest and highest
  (`seeds_spread`).
- **Over conditions:** the mean of a policy's differences from its
  comparator, one a condition, with an interval by a
  percentile bootstrap over the conditions (`Bootstrap`): the conditions
  drawn again with replacement, as many as there are, a stated number of
  times from a stated seed, and the means of the draws' differences cut at
  the interval's quantiles. The same differences, resamples and seed give
  the same interval, whatever else is worked out beside it.
- **A trade-off of two quantities, each the less the better:** the points no
  other beats on both (`pareto_front`).
- **A ranking, the less the better:** each its place, ties sharing the
  better one (`ranks`).

Values that are not comparable are the report's to show; none reaches
these, which take numbers alone.
"""

from collections.abc import Mapping, Sequence
from dataclasses import dataclass
from math import fsum
from random import Random
from statistics import fmean, stdev
from typing import Final

from greenhouse_protocol.measuring import quantile

# The interval's confidence, and the bootstrap's resamples and seed: fixed,
# and stated with every interval, so that a report is reproducible.
CONFIDENCE: Final = 0.95
BOOTSTRAP_RESAMPLES: Final = 10_000
BOOTSTRAP_SEED: Final = 0
# The fewest conditions an interval over them is drawn from: one condition
# would give one that is a point.
FEWEST_CONDITIONS: Final = 2


@dataclass(frozen=True)
class Spread:
    """A policy's values at its seeds on one condition: their mean, their
    sample standard deviation (none for one seed), the lowest and highest,
    and how many."""

    mean: float
    sd: float | None
    low: float
    high: float
    seeds: int


def seeds_spread(values: Sequence[float]) -> Spread:
    """The mean and spread of a policy's values at its seeds, on one
    condition. Refused for no value."""
    if not values:
        raise ValueError("a policy's seeds give at least one value")
    return Spread(
        mean=fmean(values),
        sd=stdev(values) if len(values) > 1 else None,
        low=min(values),
        high=max(values),
        seeds=len(values),
    )


@dataclass(frozen=True)
class Bootstrap:
    """A percentile bootstrap over conditions: its resamples, its seed and
    its confidence. See the module."""

    resamples: int = BOOTSTRAP_RESAMPLES
    seed: int = BOOTSTRAP_SEED
    confidence: float = CONFIDENCE

    def __post_init__(self) -> None:
        if self.resamples < 1:
            raise ValueError("a bootstrap draws at least once")
        if not 0 < self.confidence < 1:
            raise ValueError(f"an interval's confidence is between 0 and 1, not {self.confidence}")

    def interval(self, values: Sequence[float]) -> tuple[float, float]:
        """The interval of the mean of `values`, one a condition: the
        quantiles at (1 − confidence)/2 and (1 + confidence)/2 of the means
        of the resamples. Refused for fewer than two values."""
        if len(values) < FEWEST_CONDITIONS:
            raise ValueError(f"an interval over conditions needs {FEWEST_CONDITIONS} or more")
        draws = Random(self.seed)
        means = [
            fsum(draws.choices(values, k=len(values))) / len(values) for _ in range(self.resamples)
        ]
        tail = (1 - self.confidence) / 2
        return quantile(means, tail), quantile(means, 1 - tail)


def pareto_front(points: Mapping[str, tuple[float, float]]) -> frozenset[str]:
    """The points no other beats on both quantities, each the less the
    better: one is beaten by another as low or lower on both and lower on
    one. Points alike beat neither."""

    def beaten(mine: tuple[float, float]) -> bool:
        return any(
            other[0] <= mine[0] and other[1] <= mine[1] and other != mine
            for other in points.values()
        )

    return frozenset(name for name, point in points.items() if not beaten(point))


def ranks(scores: Mapping[str, float]) -> dict[str, int]:
    """Each its place from 1, the least score first, ties sharing the better
    place: 1, 2, 2, 4."""
    return {
        name: 1 + sum(other < score for other in scores.values()) for name, score in scores.items()
    }
