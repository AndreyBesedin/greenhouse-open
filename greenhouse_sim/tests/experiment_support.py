"""The policies the tests of an experiment's runner give it, in a module a
worker's process imports by its name: one that opens a door, and one that
opens it once its test has been told what it waits for."""

import time
from datetime import datetime
from pathlib import Path
from typing import Final

from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext
from greenhouse_protocol.contracts.policy import Decision, Delivery, PolicyIdentity, Revise
from greenhouse_protocol.plan import Asap, PlannedAction
from pydantic import JsonValue

from greenhouse_sim.units import HOUR_S

# How long a policy waits to be told, and how often it looks, in seconds.
WAITS_S: Final = 60.0
LOOKS_EVERY_S: Final = 0.02


class Doors:
    """Its first door to its level, and its seed's share of what is left,
    at each decision."""

    identity: Final = PolicyIdentity(name="doors", version="1")
    decide_every_s: Final = HOUR_S

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        level = settings["level"]
        assert isinstance(level, float)
        self._level = level + (1.0 - level) * (seed or 0) / 10

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._door = min(device.device_id for device in context.devices)
        self._principal = context.principal

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        action = SetLevel(device_id=self._door, level=self._level)
        planned = PlannedAction(
            action_id=f"door_{at:%H}", action=action, timing=Asap(), proposed_by=self._principal
        )
        return Revise(actions=(planned,))

    def stop(self) -> None: ...


class DoorsOnceTold(Doors):
    """`Doors`, started once the file its setting `told` names exists: an
    episode kept running until its test has been told what it waits for."""

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        super().__init__(settings, seed)
        self._told = Path(str(settings["told"]))

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        waited_s = 0.0
        while not self._told.exists():
            if waited_s > WAITS_S:
                raise TimeoutError(f"{self._told} was not written within {WAITS_S:g} s")
            time.sleep(LOOKS_EVERY_S)
            waited_s += LOOKS_EVERY_S
        super().start(context, budget)
