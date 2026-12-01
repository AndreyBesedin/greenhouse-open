"""A stepped playback works its day out only as far as its clock needs
(`Playback.step_to`): an episode stepped so is the episode its run's days
worked out whole give, delivery for delivery and digest for digest, a plan
revised within a day, readings delivered late across midnight and all; and
it costs a day's worth of readings, not one for each revision."""

import time
from datetime import datetime, timedelta
from typing import ClassVar, Final

import pytest
from greenhouse_protocol.actions import ActionKind, SetLevel
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup, Grant
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.experiment import EpisodeRecord
from greenhouse_protocol.plan import Asap, At, PlannedAction, Principal, PrincipalKind

from greenhouse_sim.experiment import Episode, carry_out_episode
from greenhouse_sim.services.playback import Playback
from greenhouse_sim.services.simulator import Simulator
from greenhouse_sim.units import HOUR_S

POLICY: Final = Principal(kind=PrincipalKind.POLICY, id="toggles")
AUTHORISATION: Final = AuthorisationConfig(
    version=1,
    groups=(
        AuthorisationGroup(
            group_id="policies",
            principals=frozenset({POLICY}),
            grants=(Grant(kinds=frozenset({ActionKind.SET_LEVEL})),),
        ),
    ),
)


class Toggles:
    """Its heater on and off by turns at each decision, and its first
    opening half open whenever its heater is off: a plan revised at every
    decision. It keeps every delivery it was given."""

    identity: Final = PolicyIdentity(name="toggles", version="1")
    delivered: ClassVar[list[Delivery]] = []

    def __init__(self, every_s: float) -> None:
        self.decide_every_s: float = every_s
        self._on = False

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._principal = context.principal
        self._heater = next(d.device_id for d in context.devices if "heats" in d.does)
        self._vent = min(d.device_id for d in context.devices if "opens" in d.does)
        Toggles.delivered.clear()

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        Toggles.delivered.append(delivered)
        self._on = not self._on
        actions = (
            SetLevel(device_id=self._heater, level=1.0 if self._on else 0.0),
            SetLevel(device_id=self._vent, level=0.0 if self._on else 0.5),
        )
        planned = tuple(
            PlannedAction(
                action_id=f"{action.device_id}_{at:%d%H%M}",
                action=action,
                timing=Asap(),
                proposed_by=self._principal,
            )
            for action in actions
        )
        return Revise(actions=planned)

    def stop(self) -> None: ...


class Tomorrow(Toggles):
    """At its first decision, its heater on at 1 h the next day; nothing
    after: a plan changed for a later day than the one under way."""

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        Toggles.delivered.append(delivered)
        if len(Toggles.delivered) > 1:
            return Keep()
        action = SetLevel(device_id=self._heater, level=1.0)
        planned = PlannedAction(
            action_id="heater_tomorrow",
            action=action,
            timing=At(at=at + timedelta(hours=25)),
            proposed_by=self._principal,
        )
        return Revise(actions=(planned,))


def _episode(
    scenario_id: str,
    end_s: float,
    every_s: float,
    *,
    whole_days: bool,
    policy: type[Toggles] = Toggles,
) -> tuple[EpisodeRecord, list[Delivery], float]:
    """The episode's record and deliveries, and the seconds it took, its
    playback stepped as far as its clock needs, or by whole days."""
    episode = Episode(
        scenario_id=scenario_id,
        policy=policy(every_s),
        principal=POLICY,
        end_s=end_s,
        observations_every_s=60.0,
    )
    with pytest.MonkeyPatch.context() as patched:
        if whole_days:
            # The days worked out whole, as before a stepped playback worked
            # only as far as its clock needs.
            patched.setattr(
                Playback,
                "_work_day_through",
                lambda self, day, run, changes, assigned, until_s: self._work_day(
                    day, run, changes, assigned
                ),
            )
        with Simulator(authorisation=AUTHORISATION) as simulator:
            started = time.perf_counter()
            record = carry_out_episode(simulator, episode).record
            took_s = time.perf_counter() - started
    return record, list(Toggles.delivered), took_s


def _same_episode(scenario_id: str, end_s: float, every_s: float) -> tuple[float, float]:
    stepped, given, stepped_s = _episode(scenario_id, end_s, every_s, whole_days=False)
    whole, given_whole, whole_s = _episode(scenario_id, end_s, every_s, whole_days=True)
    assert stepped.digest == whole.digest
    assert given == given_whole
    assert stepped.outcomes == whole.outcomes
    # Every decision was given readings, and the plan was revised at each.
    assert all(delivery.observations for delivery in given[1:])
    assert len(stepped.outcomes) >= 2 * (len(given) - 1)
    return stepped_s, whole_s


def test_a_change_for_a_later_day_leaves_no_day_under_way_unfinished() -> None:
    """A plan changed at the first decision for 1 h the next day: the day
    under way is worked out to its end before the next one, its readings all
    delivered, as by whole days."""
    stepped, given, _ = _episode(
        "climate_box", 30 * HOUR_S, 1800.0, whole_days=False, policy=Tomorrow
    )
    whole, given_whole, _ = _episode(
        "climate_box", 30 * HOUR_S, 1800.0, whole_days=True, policy=Tomorrow
    )
    assert [len(d.observations) for d in given] == [len(d.observations) for d in given_whole]
    assert given == given_whole
    assert stepped.digest == whole.digest


def test_a_stepped_episode_is_the_episode_of_whole_days() -> None:
    """Three hours of the climate box, its plan revised every quarter hour:
    the same deliveries, outcomes and digest."""
    _same_episode("climate_box", 3 * HOUR_S, 900.0)


@pytest.mark.slow
def test_a_stepped_episode_across_midnight_is_the_episode_of_whole_days() -> None:
    """A day and two hours of the benchmark greenhouse, its plan revised every
    half hour, its back thermometer's readings delivered 30 s late and its
    CO2's a minute late, across midnight: the same deliveries, outcomes and
    digest, at a fraction of the time."""
    stepped_s, whole_s = _same_episode(
        "benchmark_greenhouse", timedelta(hours=26).total_seconds(), 1800.0
    )
    assert stepped_s < whole_s / 3
