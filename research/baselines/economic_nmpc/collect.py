"""The data the economic controller's house model is fitted on: the first
benchmark's tuning conditions, each run under levels drawn at random.

On each tuning condition of `climate-spring` version 1, its house is run
for the benchmark's episode, as the oracle reference runs (the weather to
come in its budget), by a policy that sets its heater and its roof vents
to levels drawn at random, each held for 5 to 60 minutes, and every
minute keeps what a policy reads: the latest reading of each of the
house's sensors of its air, and the weather to come. Its levels are then
read as the run carried them out, and so is the house's true air, every
minute, which the fit does not use but its error report does.

    uv run python -m research.baselines.economic_nmpc.collect SEED OUT_DIR [--days DAYS]

writes `OUT_DIR/condition-SEED.json.gz`. A condition takes about three
minutes of a run a simulated day; the four run apart.
"""

import argparse
import gzip
import json
import random
import sys
import time
from collections.abc import Sequence
from datetime import datetime
from pathlib import Path
from typing import Final

from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.authorisation import AuthorisationConfig, AuthorisationGroup
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import CapabilityContext, SourceKind
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.experiment import Condition
from greenhouse_protocol.plan import Asap, PlannedAction
from greenhouse_sim.evaluation.instruments import Instruments
from greenhouse_sim.experiment import Episode, carry_out_episode
from greenhouse_sim.services.simulator import Simulator

from greenhouse_sim.benchmarks import packaged_benchmark

BENCHMARK: Final = packaged_benchmark("climate-spring", 1)
ORACLE: Final = "economic-nmpc"
# The levels drawn: the heater's, and the roof vents', all three at one.
HEATER_LEVELS: Final = tuple(step / 10 for step in range(11))
VENT_LEVELS: Final = (0.0, 0.0, 0.0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75, 1.0)
# How long each draw is held, in minutes.
HELD_MINUTES: Final = (5, 60)
TEMPERATURE: Final = ObservationType.AIR_TEMPERATURE_C
HUMIDITY: Final = ObservationType.RELATIVE_HUMIDITY_PCT


class Excites:
    """Its heater and roof vents at levels drawn at random, every minute
    keeping what it read."""

    identity: Final = PolicyIdentity(name="excites", version="1")
    decide_every_s: Final = 60.0

    def __init__(self, seed: int) -> None:
        self._draw = random.Random(seed)
        self.kept: list[dict[str, object]] = []
        self.forecast: dict[float, dict[str, float]] = {}
        # Every reading of the house's air, by sensor: when it was taken,
        # when it was delivered, and its value.
        self.readings: dict[str, list[tuple[float, float, float]]] = {}

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._principal = context.principal
        self._heaters = [d.device_id for d in context.devices if "heats" in d.does]
        self._vents = sorted(
            d.device_id
            for d in context.devices
            if "opens" in d.does
            and any(g.allows(SetLevel(device_id=d.device_id, level=0.0)) for g in context.grants)
        )
        self.sensors = self._sensors = {
            observed: {
                s.source_id
                for s in context.sources
                if s.kind == SourceKind.SENSOR
                and any(q.observation_type == observed for q in s.quantities)
            }
            for observed in (TEMPERATURE, HUMIDITY)
        }
        self._latest: dict[str, tuple[datetime, float]] = {}
        self._start: datetime | None = None
        self._until = 0.0
        self._changes = 0

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        self._start = self._start or at
        now_s = (at - self._start).total_seconds()
        for reading in delivered.observations:
            sensor = reading.sensor_id
            if sensor is None or reading.observation_type not in self._sensors:
                continue
            if sensor not in self._sensors[reading.observation_type]:
                continue
            taken_s = (reading.timestamp - self._start).total_seconds()
            delivered_s = (
                (reading.delivered_at or reading.timestamp) - self._start
            ).total_seconds()
            self.readings.setdefault(sensor, []).append((taken_s, delivered_s, reading.value))
            last = self._latest.get(sensor)
            if last is None or reading.timestamp >= last[0]:
                self._latest[sensor] = (reading.timestamp, reading.value)
        for forecast in delivered.forecasts:
            from_s = (forecast.valid_from - self._start).total_seconds()
            self.forecast.setdefault(from_s, {})[forecast.quantity] = forecast.value
        self.kept.append(
            {
                "s": now_s,
                "temperature_c": self._mean(TEMPERATURE),
                "humidity_pct": self._mean(HUMIDITY),
            }
        )
        if now_s < self._until:
            return Keep()
        self._until = now_s + 60.0 * self._draw.randint(*HELD_MINUTES)
        heat = self._draw.choice(HEATER_LEVELS)
        vent = self._draw.choice(VENT_LEVELS)
        self._changes += 1
        actions = [
            PlannedAction(
                action_id=f"{device}_{self._changes}",
                action=SetLevel(device_id=device, level=level),
                timing=Asap(),
                proposed_by=self._principal,
            )
            for devices, level in ((self._heaters, heat), (self._vents, vent))
            for device in devices
        ]
        return Revise(actions=tuple(actions))

    def stop(self) -> None: ...

    def _mean(self, observed: ObservationType) -> float | None:
        values = [
            value
            for sensor, (_, value) in self._latest.items()
            if sensor in self._sensors[observed]
        ]
        return sum(values) / len(values) if values else None


def collect(seed: int, out: Path, days: float | None = None) -> Path:
    """Runs the tuning condition at `seed`, and writes what was kept."""
    if seed not in {c.seed for c in BENCHMARK.conditions.tuning}:
        raise SystemExit(f"seed {seed} is not one of the benchmark's tuning conditions")
    reference = BENCHMARK.reference(ORACLE)
    assert reference is not None and reference.budget is not None
    end_s = BENCHMARK.episodes.end_s if days is None else days * 86400.0
    policy = Excites(seed)
    episode = Episode(
        scenario_id=BENCHMARK.scenario.scenario_id,
        policy=policy,
        principal=BENCHMARK.principal,
        end_s=end_s,
        layout=BENCHMARK.scenario.layout,
        condition=Condition(seed=seed),
        budget=reference.budget,
        goals=BENCHMARK.context_goals(),
        cadence=BENCHMARK.episodes.cadence,
    )
    authorisation = AuthorisationConfig(
        version=1,
        groups=(
            AuthorisationGroup(
                group_id="policies",
                principals=frozenset({BENCHMARK.principal}),
                grants=BENCHMARK.grants,
            ),
        ),
    )
    started = time.perf_counter()
    with Simulator(authorisation=authorisation) as simulator:
        carried = carry_out_episode(simulator, episode)
        instruments = Instruments(simulator, carried.run, end_s)
        air = instruments.house_air
        equipment = instruments.equipment
    took_s = time.perf_counter() - started
    levels = {
        device: [(state.at_s, state.level) for state in states]
        for device, states in equipment.items()
        if device == "heater" or device.startswith("roof_vent")
    }
    data = {
        "benchmark": BENCHMARK.named.model_dump(mode="json"),
        "seed": seed,
        "end_s": end_s,
        "took_s": took_s,
        "kept": policy.kept,
        "readings": {
            sensor: {"quantity": str(quantity), "taken": readings}
            for quantity, sensors in policy.sensors.items()
            for sensor in sorted(sensors)
            if (readings := policy.readings.get(sensor)) is not None
        },
        "forecast": {f"{from_s:.0f}": values for from_s, values in sorted(policy.forecast.items())},
        "levels": levels,
        "truth": {
            "s": list(air.times_s),
            "temperature_c": list(air.temperature_c),
            "humidity_pct": list(air.relative_humidity_pct),
        },
    }
    out.mkdir(parents=True, exist_ok=True)
    path = out / f"condition-{seed}.json.gz"
    with gzip.open(path, "wt", encoding="utf-8") as file:
        json.dump(data, file)
    print(f"seed {seed}: {end_s / 86400:g} days in {took_s:.0f} s, written to {path}")
    return path


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("seed", type=int)
    parser.add_argument("out", type=Path)
    parser.add_argument("--days", type=float, default=None)
    args = parser.parse_args(argv)
    collect(args.seed, args.out, args.days)
    return 0


if __name__ == "__main__":
    sys.exit(main())
