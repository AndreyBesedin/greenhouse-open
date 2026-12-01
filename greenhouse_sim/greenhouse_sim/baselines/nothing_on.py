"""Nothing on: a baseline that keeps every device as it is (P25.5, decision
0081).

It never gives a plan, so the run keeps each device where it stands: in a
scenario with no controller and no daily commands, as a benchmark's is,
every device stays off. It is the floor the other baselines are compared
with: no heat given, and the air as the weather leaves it. It takes no
settings and draws nothing.
"""

from datetime import datetime
from typing import Final

from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity
from pydantic import JsonValue

# A decision every five minutes, as the other simple rules decide.
STEP_S: Final = 300.0


class NothingOn:
    """The rule: keep the plan, which is none, at every decision. Refused
    with settings or a seed, which it has no use for."""

    identity: Final = PolicyIdentity(name="nothing_on", version="1")
    decide_every_s: Final = STEP_S

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if settings:
            raise ValueError(f"nothing on takes no settings, not {sorted(settings)}")
        if seed is not None:
            raise ValueError("nothing on draws nothing: it takes no seed")

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        """An episode starts: it reads nothing of its context."""

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        return Keep()

    def stop(self) -> None:
        """An episode ends: it remembers nothing."""
