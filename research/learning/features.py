"""What a learned climate policy reads, what it sets, and what its training
counts, all from what its runner delivers (`Delivery`): the same code at
training and at evaluation, so that it is trained on the inputs it is
evaluated on (the research priorities' next experiments, item 4).

- **What it reads** (`Readings.inputs`): at each decision, a vector of
  `INPUTS`, each a reading or a time scaled by fixed, physical constants
  (`SCALES`), never by anything a run measured:
  - the house's air temperature, the mean of the latest reading of each of
    its sensors, and the mean of every reading delivered since the last
    decision; its relative humidity, CO₂ and light (PAR), likewise, as the
    mean of those delivered;
  - the outside air's temperature and relative humidity, and the wind's
    speed, from the weather station;
  - the heat its meter counted in its latest hour;
  - the time of the run's day, as its sine and cosine, whether the day's
    temperature band holds, and how far the air reads from the foot and
    the top of the band in force;
  - the levels it last set its heater and its vents to.

  A quantity with no reading yet reads at its scale's centre.
- **What it sets** (`Levels`): two levels in [0, 1], the heater's and the
  roof vents', each from an output in [−1, 1] and rounded to `LEVEL_STEP`;
  every fan runs while the vents are open, as the thermostat's circulation
  does (`baselines.thermostat_and_vents`). A device's level is set only when
  it changes, and the plan kept when none does.
- **What its training counts** (`Readings.counted`): from the same
  readings, what the benchmark's priced score weighs, as the sensors read
  it and the meter counts it rather than as the house is:
  - the heat the meter counted, MJ m⁻²;
  - for each goal with bounds, how far outside them each reading of its
    quantity in the house is, in the goal's hours, each reading standing
    for the time between readings and the sensors' readings averaged: K·h
    or %·h.

  It reads nothing the policy does not: no true state, no score.

The day is counted from the run's start, the first decision's time, as the
matched rule policies count it.
"""

import math
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from datetime import datetime
from typing import Final

import numpy as np
from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.context import SECONDS_PER_DAY, CapabilityContext, DeviceControl, Goal
from greenhouse_protocol.contracts.policy import Decision, Keep, Revise
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.plan import Asap, PlannedAction
from greenhouse_sim.baselines.house import devices_by_role, sensors_of
from numpy.typing import NDArray

# The version of what it reads and sets: a policy trained on one is
# evaluated on the same.
FEATURES_VERSION: Final = 1

AIR: Final = ObservationType.AIR_TEMPERATURE_C
HUMIDITY: Final = ObservationType.RELATIVE_HUMIDITY_PCT
CO2: Final = ObservationType.CO2_PPM
LIGHT: Final = ObservationType.PAR_UMOL_M2_S
OUTSIDE_AIR: Final = ObservationType.OUTSIDE_AIR_TEMPERATURE_C
OUTSIDE_HUMIDITY: Final = ObservationType.OUTSIDE_RELATIVE_HUMIDITY_PCT
WIND: Final = ObservationType.OUTSIDE_WIND_SPEED_M_S
HEAT: Final = ObservationType.HEATING_ENERGY_INCREMENT_MJ_M2
# The quantities read from the house's and the station's sensors.
SENSED: Final = (AIR, HUMIDITY, CO2, LIGHT, OUTSIDE_AIR, OUTSIDE_HUMIDITY, WIND)
# A goal's quantity, by its unit.
QUANTITY_OF_UNIT: Final = {"°C": AIR, "%": HUMIDITY}

# Each input's centre and scale: (value - centre) / scale.
SCALES: Final[dict[str, tuple[float, float]]] = {
    "air_latest_c": (20.0, 5.0),
    "air_c": (20.0, 5.0),
    "humidity_pct": (80.0, 15.0),
    "co2_ppm": (600.0, 300.0),
    "light_umol_m2_s": (0.0, 500.0),
    "outside_air_c": (10.0, 10.0),
    "outside_humidity_pct": (75.0, 20.0),
    "wind_m_s": (0.0, 5.0),
    "heat_last_hour_mj_m2": (0.0, 0.3),
    "above_foot_k": (0.0, 5.0),
    "below_top_k": (0.0, 5.0),
}
INPUTS: Final = (
    *SCALES,
    "time_of_day_sin",
    "time_of_day_cos",
    "day_band",
    "heater_level",
    "vents_level",
)
# The inputs are held within these, a reading far off its scale included.
INPUT_BOUND: Final = 10.0

# What it sets, by what the devices do, and how finely.
HEATS: Final = "heats"
OPENS: Final = "opens"
MOVES_AIR: Final = "moves_air"
ROLES: Final = (HEATS, OPENS, MOVES_AIR)
OUTPUTS: Final = ("heater", "vents")
LEVEL_STEP: Final = 0.1
# The heat a counted reading comes as.
HEAT_COUNTED: Final = "heat"


def _scaled(name: str, value: float) -> float:
    centre, scale = SCALES[name]
    return (value - centre) / scale


def _mean(values: Sequence[float]) -> float | None:
    return sum(values) / len(values) if values else None


def _outside(value: float, goal: Goal) -> float:
    if goal.low is not None and value < goal.low:
        return goal.low - value
    if goal.high is not None and value > goal.high:
        return value - goal.high
    return 0.0


@dataclass(frozen=True)
class Band:
    """A temperature goal with both bounds and hours: a band."""

    goal: Goal

    def holds_at(self, time_of_day_s: float) -> bool:
        return self.goal.hours is None or self.goal.hours.holds_at(time_of_day_s)


class Readings:
    """What a policy has read, decision by decision, from its context's
    sensors: see the module. `every_s` is how often a sensor reads, the time
    each of its readings stands for in what is counted."""

    def __init__(self, context: CapabilityContext, every_s: float) -> None:
        self._sensors = {quantity: sensors_of(context, quantity) for quantity in SENSED}
        if not self._sensors[AIR]:
            raise ValueError(
                "a learned policy reads the house's air temperature: no sensor reads it"
            )
        self._every_h = every_s / 3600.0
        self._goals = tuple(
            goal
            for goal in context.goals
            if goal.unit in QUANTITY_OF_UNIT and (goal.low is not None or goal.high is not None)
        )
        self._bands = tuple(
            Band(goal)
            for goal in self._goals
            if QUANTITY_OF_UNIT[goal.unit] == AIR and goal.low is not None and goal.high is not None
        )
        if not self._bands:
            raise ValueError(
                "a learned policy reads the air against its bands: the context has none"
            )
        self._latest: dict[str, Observation] = {}
        self._window: dict[ObservationType, float] = {}
        self._heat_last_hour = 0.0
        self._start: datetime | None = None
        self._time_of_day_s = 0.0

    @property
    def goals(self) -> tuple[Goal, ...]:
        """The goals whose readings it counts: those with bounds on a
        quantity it reads."""
        return self._goals

    def read(self, at: datetime, observations: Iterable[Observation]) -> dict[str, float]:
        """Reads a decision's delivery, at `at`, and gives what it counts:
        the heat metered and each goal's excess, by the goal's id."""
        if self._start is None:
            self._start = at
        self._time_of_day_s = self._of_the_day(at)
        delivered: dict[ObservationType, list[float]] = {}
        counted = dict.fromkeys((goal.goal_id for goal in self._goals), 0.0)
        heat = 0.0
        for reading in observations:
            if reading.observation_type == HEAT:
                heat += reading.value
                self._heat_last_hour = reading.value
                continue
            quantity = reading.observation_type
            sensor = reading.sensor_id
            if quantity not in self._sensors or sensor not in self._sensors[quantity]:
                continue
            delivered.setdefault(quantity, []).append(reading.value)
            last = self._latest.get(sensor)
            if last is None or reading.timestamp >= last.timestamp:
                self._latest[sensor] = reading
            self._count(reading, counted)
        for observed, values in delivered.items():
            self._window[observed] = sum(values) / len(values)
        counted[HEAT_COUNTED] = heat
        return counted

    def _of_the_day(self, at: datetime) -> float:
        assert self._start is not None
        return (at - self._start).total_seconds() % SECONDS_PER_DAY

    def _count(self, reading: Observation, counted: dict[str, float]) -> None:
        sensors = len(self._sensors[reading.observation_type])
        time_of_day_s = self._of_the_day(reading.timestamp)
        for goal in self._goals:
            if QUANTITY_OF_UNIT[goal.unit] != reading.observation_type:
                continue
            if goal.hours is not None and not goal.hours.holds_at(time_of_day_s):
                continue
            counted[goal.goal_id] += _outside(reading.value, goal) * self._every_h / sensors

    def _latest_mean(self, quantity: ObservationType) -> float | None:
        return _mean(
            [
                reading.value
                for sensor, reading in self._latest.items()
                if sensor in self._sensors[quantity]
            ]
        )

    def inputs(self, levels: Mapping[str, float]) -> NDArray[np.float64]:
        """What the policy reads now, `levels` the heater's and the vents'
        as it last set them: see the module."""
        air_latest = self._latest_mean(AIR)
        air = self._window.get(AIR, air_latest)
        band = next(
            (band for band in self._bands if band.holds_at(self._time_of_day_s)), self._bands[0]
        )
        day = band.goal.hours is not None and band.goal.hours.from_s < band.goal.hours.to_s
        raw: dict[str, float | None] = {
            "air_latest_c": air_latest,
            "air_c": air,
            "humidity_pct": self._window.get(HUMIDITY),
            "co2_ppm": self._window.get(CO2),
            "light_umol_m2_s": self._window.get(LIGHT),
            "outside_air_c": self._window.get(OUTSIDE_AIR),
            "outside_humidity_pct": self._window.get(OUTSIDE_HUMIDITY),
            "wind_m_s": self._window.get(WIND),
            "heat_last_hour_mj_m2": self._heat_last_hour,
            "above_foot_k": None if air is None else air - _bound(band.goal.low),
            "below_top_k": None if air is None else _bound(band.goal.high) - air,
        }
        scaled = [0.0 if value is None else _scaled(name, value) for name, value in raw.items()]
        angle = 2.0 * math.pi * self._time_of_day_s / SECONDS_PER_DAY
        scaled += [
            math.sin(angle),
            math.cos(angle),
            1.0 if day else 0.0,
            levels[OUTPUTS[0]],
            levels[OUTPUTS[1]],
        ]
        return np.clip(np.asarray(scaled, dtype=np.float64), -INPUT_BOUND, INPUT_BOUND)


def _bound(value: float | None) -> float:
    assert value is not None  # a band has both bounds
    return value


def level_of(output: float) -> float:
    """A level in [0, 1] from an output in [−1, 1], rounded to the step."""
    level = (min(max(output, -1.0), 1.0) + 1.0) / 2.0
    return round(round(level / LEVEL_STEP) * LEVEL_STEP, 6)


class Levels:
    """The levels a policy sets its devices to, from its two outputs: see
    the module. Its devices are those of its context it may set, by what
    they do; a door that opens is one the benchmark does not grant."""

    def __init__(self, context: CapabilityContext) -> None:
        self._principal = context.principal
        self._devices: dict[str, tuple[DeviceControl, str]] = devices_by_role(context, ROLES)
        if not any(role == HEATS for _, role in self._devices.values()):
            raise ValueError("a learned policy heats: the context grants it no heater")
        self._set = {device_id: device.low for device_id, (device, _) in self._devices.items()}
        self._changes = dict.fromkeys(self._devices, 0)
        self.levels = dict.fromkeys(OUTPUTS, 0.0)

    def decide(self, outputs: Sequence[float]) -> Decision:
        """The decision that sets the devices from `outputs`, the heater's
        and the vents', each in [−1, 1]: a revision of the devices whose
        level changes, or the plan kept."""
        if len(outputs) != len(OUTPUTS):
            raise ValueError(f"a learned policy gives {len(OUTPUTS)} outputs, not {len(outputs)}")
        heater, vents = (level_of(float(output)) for output in outputs)
        self.levels = {OUTPUTS[0]: heater, OUTPUTS[1]: vents}
        wanted = {HEATS: heater, OPENS: vents, MOVES_AIR: 1.0 if vents > 0.0 else 0.0}
        actions = []
        for device_id, (device, role) in self._devices.items():
            level = min(max(wanted[role], device.low), device.high)
            if level == self._set[device_id]:
                continue
            self._set[device_id] = level
            self._changes[device_id] += 1
            actions.append(
                PlannedAction(
                    action_id=f"{device_id}_{self._changes[device_id]}",
                    action=SetLevel(device_id=device_id, level=level),
                    timing=Asap(),
                    proposed_by=self._principal,
                )
            )
        return Revise(actions=tuple(actions)) if actions else Keep()
