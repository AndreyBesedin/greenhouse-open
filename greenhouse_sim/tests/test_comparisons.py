"""The statistics of a comparison on a benchmark (P25.10): a stochastic
policy's seeds averaged with their spread, a bootstrap interval over
conditions that holds a known difference and is drawn the same each time,
the trade-off's front, and a ranking with ties."""

from random import Random
from statistics import fmean

import pytest

from greenhouse_sim.evaluation.comparisons import (
    BOOTSTRAP_RESAMPLES,
    BOOTSTRAP_SEED,
    CONFIDENCE,
    Bootstrap,
    Spread,
    pareto_front,
    ranks,
    seeds_spread,
)

# Each condition's difference: 3 and a deviation that sums to nothing, so
# that their mean is 3 exactly.
KNOWN: list[float] = [3.0 + deviation for deviation in (0.4, -0.3, 0.1, -0.2, 0.3, -0.1, 0.2, -0.4)]


def test_a_stochastic_policys_seeds_are_averaged_and_their_spread_given() -> None:
    assert seeds_spread([2.0, 4.0, 6.0]) == Spread(mean=4.0, sd=2.0, low=2.0, high=6.0, seeds=3)
    # One seed has no spread.
    assert seeds_spread([5.0]) == Spread(mean=5.0, sd=None, low=5.0, high=5.0, seeds=1)
    with pytest.raises(ValueError, match="at least one"):
        seeds_spread([])


def test_the_interval_over_conditions_holds_a_known_difference() -> None:
    low, high = Bootstrap().interval(KNOWN)

    assert fmean(KNOWN) == pytest.approx(3.0)
    assert low < 3.0 < high
    # Within the differences' own range, and narrower than it: the
    # interval is of their mean.
    assert min(KNOWN) < low and high < max(KNOWN)
    # No difference, or one the other way, is outside it.
    assert low > 0
    assert Bootstrap().interval([-value for value in KNOWN]) == pytest.approx((-high, -low))


def test_the_same_difference_on_every_condition_has_no_width() -> None:
    assert Bootstrap().interval([1.5, 1.5, 1.5]) == (1.5, 1.5)


def test_the_bootstrap_is_drawn_the_same_each_time_from_its_stated_seed() -> None:
    stated = Bootstrap()

    assert (stated.resamples, stated.seed, stated.confidence) == (
        BOOTSTRAP_RESAMPLES,
        BOOTSTRAP_SEED,
        CONFIDENCE,
    )
    assert stated.interval(KNOWN) == Bootstrap().interval(KNOWN)
    # Whatever else is drawn before it.
    stated.interval([9.0, -9.0, 4.0])
    assert stated.interval(KNOWN) == Bootstrap().interval(KNOWN)
    # Another seed draws other resamples: few enough here for their
    # quantiles to differ.
    assert Bootstrap(resamples=100, seed=1).interval(KNOWN) != Bootstrap(resamples=100).interval(
        KNOWN
    )


def test_the_interval_is_the_resampled_means_quantiles() -> None:
    """Worked out again here from the resamples drawn as the bootstrap
    draws them: the conditions drawn with replacement, as many as there
    are, from its seed."""
    values = [1.0, 2.0, 4.0]
    draws = Random(7)
    means = sorted(fmean(draws.choices(values, k=3)) for _ in range(200))

    low, high = Bootstrap(resamples=200, seed=7, confidence=0.9).interval(values)

    # The 5 % and 95 % quantiles, linearly between the closest ranks:
    # ranks 9.95 and 189.05 of 0 to 199.
    assert low == pytest.approx(means[9] + 0.95 * (means[10] - means[9]))
    assert high == pytest.approx(means[189] + 0.05 * (means[190] - means[189]))


def test_an_interval_needs_two_conditions_and_a_confidence_below_one() -> None:
    with pytest.raises(ValueError, match="2 or more"):
        Bootstrap().interval([3.0])
    with pytest.raises(ValueError, match="between 0 and 1"):
        Bootstrap(confidence=1.0)
    with pytest.raises(ValueError, match="at least once"):
        Bootstrap(resamples=0)


def test_a_point_beaten_on_both_is_not_on_the_front() -> None:
    points = {
        "nothing": (0.0, 40.0),
        "conventional": (100.0, 10.0),
        "thermostat": (103.0, 8.0),
        "wasteful": (120.0, 12.0),
        # As much heat as the conventional, and longer outside: beaten.
        "as_warm_longer_out": (100.0, 11.0),
        # Alike the thermostat: neither beats the other.
        "twin": (103.0, 8.0),
    }

    assert pareto_front(points) == {"nothing", "conventional", "thermostat", "twin"}
    assert pareto_front({}) == frozenset()


def test_a_ranking_puts_the_least_first_and_ties_share_the_better_place() -> None:
    assert ranks({"a": 2.0, "b": 1.0, "c": 2.0, "d": 3.0}) == {"b": 1, "a": 2, "c": 2, "d": 4}
