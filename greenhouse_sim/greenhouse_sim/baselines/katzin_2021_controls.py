"""The conventional controller (P25.6, decision 0081): GreenLight's
rule-based climate controls for Katzin (2021), their heating and
ventilation lines with their smoothed proportional bands, for the heater
and the roof vents, run as a policy on what the house's sensors read.

The lines are written from GreenLight 2.0.7's `controls_katzin_2021.json`
("Heating" and "Ventilation") and Katzin (2021, Eq. 4.4), every number a
setting with GreenLight's value as its default (`Katzin2021Settings`):

- **heating** (`uBoil`): the heater's level rises from about 0.01 at the
  heating setpoint, 19.5 °C by day and 18.5 °C by night, to about 0.99 a
  kelvin below it;
- **venting** (`uRoof`): the vents' level is the larger of venting for
  heat (`ventHeat`), from 0.01 at 5 K above the heating setpoint to 0.99
  4 K above that, and venting for humidity (`ventRh`), from 0.01 at 87 %
  over a band of 50 %; but no more than closing for the cold allows
  (`ventCold`), from 0.99 a kelvin below the heating setpoint to 0.01 two
  kelvin below it.

It departs from GreenLight as its provenance file lists
(`katzin_2021_controls.provenance.json`): the air's temperature and
relative humidity are the mean of the latest reading of each of the
house's sensors of them (`house.LatestReadings`); it is day while its day
sensor, a PAR sensor in the house, reads above zero, and night until it
has read, as GreenLight's day switch defaults to; it decides every minute;
and each level is rounded to a step of 0.05, a device's sent only when its
rounded level changes. Every heater its grants let it set takes the
heating's level, as a share of its full power; every device that opens
and that it may set takes the vents'; it sets nothing else, so a fan or a
dehumidifier stays as the run starts it. Each device is taken to start at
its lowest level, as a scenario with no controller starts them. It draws
nothing, so it takes no seed.

The rules' bands, step and cadence (`ConventionalRules`) and the policy
that runs them (`ConventionalController`) are apart from where their
setpoints come from: GreenLight's by day and by night here
(`Katzin2021Settings`, `Katzin2021Controls`), and a grower's by hour of
the day in `agc4_reference_setpoints`.
"""

import math
from abc import ABC, abstractmethod
from dataclasses import dataclass
from datetime import datetime
from typing import Annotated, Final

from greenhouse_protocol.actions import Identifier, SetLevel
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import SECONDS_PER_DAY, CapabilityContext, DeviceControl
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.plan import Asap, PlannedAction
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    NegativeFloat,
    NonNegativeFloat,
    PositiveFloat,
)

from greenhouse_sim.baselines.house import LatestReadings, devices_by_role, sensors_of
from greenhouse_sim.units import PERCENT

# What each device it sets does, as a context names it, in the order a
# device that does both is taken for the first.
HEATS: Final = "heats"
OPENS: Final = "opens"
ROLES: Final = (HEATS, OPENS)
# What it reads: the house's air, and the light its day is told by.
TEMPERATURE: Final = ObservationType.AIR_TEMPERATURE_C
HUMIDITY: Final = ObservationType.RELATIVE_HUMIDITY_PCT
LIGHT: Final = ObservationType.PAR_UMOL_M2_S
# A smoothed band runs from about 1 % of its range at its setpoint to
# about 99 % at its far edge, so its logistic's slope carries ln(100)
# (Katzin 2021, Eq. 4.4).
LOG_HUNDRED: Final = math.log(100.0)

# A relative humidity, in percent, above dry air and at most saturated.
type HumidityPct = Annotated[float, Field(gt=0.0, le=PERCENT)]
# A level's step: more than nothing, and at most the whole range.
type LevelStep = Annotated[float, Field(gt=0.0, le=1.0)]


def smoothed_band(
    value: float, setpoint: float, band: float, *, low: float = 0.0, high: float = 1.0
) -> float:
    """Katzin's (2021, Eq. 4.4) smoothed proportional control, GreenLight's
    `proportionalControl(processVar, setPt, pBand, min_val, max_val)`: a
    logistic in `value` from `low` to `high`, 1/101 of the way at
    `setpoint`, half way at `setpoint + band / 2` and 100/101 of the way at
    `setpoint + band`, in the units of `value`. A positive band rises with `value`, a
    negative one falls; it never reaches its ends."""
    # -2 / band, as GreenLight writes it: the same number to the bit.
    exponent = -(2 / band) * LOG_HUNDRED * (value - setpoint - band / 2)
    # Where the exponent is positive, its reciprocal's, which cannot
    # overflow as exp does past about 709.
    if exponent > 0:
        shrunk = math.exp(-exponent)
        return low + (high - low) * (shrunk / (1 + shrunk))
    return low + (high - low) * (1 / (1 + math.exp(exponent)))


@dataclass(frozen=True)
class Setpoints:
    """What the lines steer to: the heating setpoint (GreenLight's
    `heatSetPoint`) and venting for heat's (`heatMax`), in °C, and venting
    for humidity's, a relative humidity in %."""

    heating_c: float
    venting_c: float
    humidity_pct: float


@dataclass(frozen=True)
class Lines:
    """The lines at a moment: its setpoints; the heater's level (`uBoil`);
    venting for heat (`ventHeat`), for humidity (`ventRh`) and the cold's
    cap on both (`ventCold`); and the vents' level (`uRoof`). Each level a
    share of full, from 0 to 1."""

    setpoints: Setpoints
    heater: float
    for_heat: float
    for_humidity: float
    for_cold: float
    vents: float


class ConventionalRules(BaseModel):
    """The rules' bands, each with GreenLight's value as its default, by
    its key in `controls_katzin_2021.json`, and the controller's own step
    and cadence, each with its default: see each field. Whatever setpoints
    they steer to. A band keeps GreenLight's sign, negative where its line
    falls as the air warms, and is refused with the other."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    # The heating's band below its setpoint, in K (`tHeatBand`).
    heating_band_c: NegativeFloat = -1.0
    # Venting for heat's band above its setpoint, in K (`ventHeatPband`).
    venting_band_c: PositiveFloat = 4.0
    # Venting for humidity's band above its setpoint, in % (`ventRhPband`).
    humidity_band_pct: PositiveFloat = 50.0
    # Closing the vents for the cold: from how far below the heating
    # setpoint, in K (`tVentOff`), over a band below that (`ventColdPband`).
    vents_off_below_c: NonNegativeFloat = 1.0
    cold_band_c: NegativeFloat = -1.0
    # Each level's step: a level is rounded to the nearest, and sent only
    # when its rounded level changes. And how often it decides, in seconds
    # of the run's clock: every minute, as the house's sensors read.
    level_step: LevelStep = 0.05
    decide_every_s: PositiveFloat = 60.0

    def lines(self, air_c: float, humidity_pct: float, setpoints: Setpoints) -> Lines:
        """The lines when the air is at `air_c` °C and `humidity_pct` %
        relative humidity, steered to `setpoints`."""
        heating_c = setpoints.heating_c
        heater = smoothed_band(air_c, heating_c, self.heating_band_c)
        for_heat = smoothed_band(air_c, setpoints.venting_c, self.venting_band_c)
        for_humidity = smoothed_band(humidity_pct, setpoints.humidity_pct, self.humidity_band_pct)
        for_cold = smoothed_band(
            air_c, heating_c - self.vents_off_below_c, self.cold_band_c, low=1.0, high=0.0
        )
        return Lines(
            setpoints=setpoints,
            heater=heater,
            for_heat=for_heat,
            for_humidity=for_humidity,
            for_cold=for_cold,
            vents=min(for_cold, max(for_heat, for_humidity)),
        )

    def rounded(self, level: float) -> float:
        """A level rounded to the nearest step, half a step up."""
        return math.floor(level / self.level_step + 1 / 2) * self.level_step


class Katzin2021Settings(ConventionalRules):
    """The rules' settings: their bands, step and cadence
    (`ConventionalRules`), and GreenLight's setpoints, each with
    GreenLight's value as its default, by its key in
    `controls_katzin_2021.json`, and the day they are told by: see each
    field."""

    # The heating setpoints, by day and by night, in °C (`tSpDay`,
    # `tSpNight`).
    heating_day_c: float = 19.5
    heating_night_c: float = 18.5
    # Venting for heat: from how far above the heating setpoint, in K
    # (`heatDeadZone`).
    venting_dead_zone_c: NonNegativeFloat = 5.0
    # Venting for humidity: from a relative humidity, in % (`rhMax`;
    # GreenLight allows no mechanical dehumidification, `mechAllowed` 0,
    # so its line starts there).
    humidity_max_pct: HumidityPct = 87.0
    # The PAR sensor its day is told by, by its id: none for the house's
    # only one. And the reading it is day above, in µmol m⁻² s⁻¹: none of
    # GreenLight's, whose day switch is a weather file's column.
    day_sensor: Identifier | None = None
    day_above_umol_m2_s: NonNegativeFloat = 0.0

    def setpoints(self, is_day: float) -> Setpoints:
        """The setpoints when GreenLight's day switch is `is_day`: 0 by
        night, 1 by day, and a share between while it ramps."""
        heating_c = is_day * self.heating_day_c + (1 - is_day) * self.heating_night_c
        return Setpoints(
            heating_c=heating_c,
            venting_c=heating_c + self.venting_dead_zone_c,
            humidity_pct=self.humidity_max_pct,
        )


class ConventionalController(ABC):
    """The rules as a policy, wherever their setpoints come from
    (`_setpoints`): at each decision, the lines worked out from the mean
    of the latest reading of each of the house's sensors of the air's
    temperature and relative humidity, and each level rounded and sent
    when it changes, to every heater and every device that opens its
    grants let it set. Refused, as an episode starts, with no sensor of the
    house's air temperature or relative humidity."""

    rules: ConventionalRules

    @property
    def decide_every_s(self) -> float:
        return self.rules.decide_every_s

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._principal = context.principal
        sensors = {observed: sensors_of(context, observed) for observed in (TEMPERATURE, HUMIDITY)}
        for observed, sensed in sensors.items():
            if not sensed:
                raise ValueError(f"the rules read the house's {observed}: no sensor reads it")
        self._readings = LatestReadings(sensors | self._more_sensors(context))
        self._devices = devices_by_role(context, ROLES)
        self._levels = {device_id: device.low for device_id, (device, _) in self._devices.items()}
        self._changes = dict.fromkeys(self._devices, 0)
        self._start: datetime | None = None

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        if self._start is None:
            self._start = at
        self._readings.read(delivered.observations)
        air_c = self._readings.mean(TEMPERATURE)
        humidity_pct = self._readings.mean(HUMIDITY)
        if air_c is None or humidity_pct is None:
            return Keep()
        time_of_day_s = (at - self._start).total_seconds() % SECONDS_PER_DAY
        lines = self.rules.lines(air_c, humidity_pct, self._setpoints(time_of_day_s, air_c))
        wanted = {HEATS: lines.heater, OPENS: lines.vents}
        actions = []
        for device_id, (device, role) in self._devices.items():
            level = _within(device, self.rules.rounded(wanted[role]))
            if level == self._levels[device_id]:
                continue
            self._levels[device_id] = level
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

    def stop(self) -> None:
        """An episode ends: its clock is forgotten, and the next starts
        afresh."""
        self._start = None

    def _more_sensors(self, context: CapabilityContext) -> dict[ObservationType, frozenset[str]]:
        """The sensors it reads besides the air's, by quantity: none."""
        return {}

    @abstractmethod
    def _setpoints(self, time_of_day_s: float, air_c: float) -> Setpoints:
        """The setpoints at a time of the run's day, in seconds from its
        start's time of day, the air reading `air_c` °C."""


class Katzin2021Controls(ConventionalController):
    """The controller, its devices and sensors from its context: see the
    module. Refused with settings its settings' model refuses, with a
    seed, and, as an episode starts, with no sensor of the house's air
    temperature or relative humidity, or with no PAR sensor its day can be
    told by: none, the one its settings name not among them, or several
    and none named."""

    identity: Final = PolicyIdentity(name="katzin_2021_controls", version="1")

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if seed is not None:
            raise ValueError("the rules draw nothing: they take no seed")
        self.settings = Katzin2021Settings.model_validate(settings)
        self.rules = self.settings

    def _more_sensors(self, context: CapabilityContext) -> dict[ObservationType, frozenset[str]]:
        return {LIGHT: frozenset({_day_sensor(context, self.settings.day_sensor)})}

    def _setpoints(self, time_of_day_s: float, air_c: float) -> Setpoints:
        """GreenLight's setpoints by day while the day sensor's latest
        reading is above the settings' threshold, and by night otherwise,
        before it has read too."""
        light = self._readings.mean(LIGHT)
        by_day = light is not None and light > self.settings.day_above_umol_m2_s
        return self.settings.setpoints(1.0 if by_day else 0.0)


def _day_sensor(context: CapabilityContext, named: str | None) -> str:
    """The PAR sensor in the house the day is told by: the one `named`, or
    the house's only one."""
    found = sensors_of(context, LIGHT)
    if named is not None:
        if named not in found:
            raise ValueError(
                f"the rules tell the day by {named!r}, which is not one of the house's PAR"
                f" sensors: {sorted(found)}"
            )
        return named
    if len(found) != 1:
        raise ValueError(
            "the rules tell the day by one of the house's PAR sensors, named by their"
            f" day_sensor setting when there are several: there are {sorted(found)}"
        )
    return next(iter(found))


def _within(device: DeviceControl, level: float) -> float:
    """A level held within its device's range."""
    return min(max(level, device.low), device.high)
