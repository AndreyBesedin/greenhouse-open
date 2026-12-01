"""The house's own controller, a privileged reference (P25.7, decision
0081).

Its policy keeps everything: it gives no plan, so the run's climate
controller runs the house, its loops reading the house's true air rather
than its sensors, as no policy may (decision 0058). It is run on the
benchmark's reference scenario, the benchmark's house with its loops
chosen by its manifest (`benchmark_greenhouse_loops`), as its benchmark's
`controller-loops` reference, and reported beside the matched baselines,
never ranked with them. Its loops' numbers are its scenario's, which its
provenance file names. It takes no settings and draws nothing.
"""

from datetime import datetime
from typing import Final

from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity
from pydantic import JsonValue

from greenhouse_sim.units import HOUR_S

# A decision every hour, the least a benchmark asks of a policy: it decides
# nothing.
STEP_S: Final = HOUR_S


class ControllerLoops:
    """The reference: keep the plan, which is none, so that the loops run
    the house. Refused with settings or a seed, which it has no use for."""

    identity: Final = PolicyIdentity(name="controller_loops", version="1")
    decide_every_s: Final = STEP_S

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if settings:
            raise ValueError(f"the controller's loops take no settings, not {sorted(settings)}")
        if seed is not None:
            raise ValueError("the controller's loops draw nothing: they take no seed")

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        """An episode starts: it reads nothing of its context."""

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        return Keep()

    def stop(self) -> None:
        """An episode ends: it remembers nothing."""
