"""A thermostat and a vent rule, with hysteresis (P25.5, decision 0081): a
rule of the repository's own, after the structure of the climate
controller's loops (`greenhouse_sim.climate.control`, P11), run as a policy
on what the house's sensors read rather than on the house's true air.

- **Heating:** every heater on while the air reads below the setpoint by
  half the heating band, off once it reads above it by as much, a setpoint
  by day and another by night.
- **Venting:** every vent open, to its settings' level, while the air reads
  above the venting setpoint, closed once it reads below it by the venting
  band; and every fan running while the vents are open, as the
  controller's circulation loop does from its first stage. Each period's
  venting band closes the vents above where the heater switches off by the
  dead band at least, so that the house never heats and vents at once.
- **Drying:** every dehumidifier on while the air's relative humidity
  reads above the limit by half its band, off once it reads below it by as
  much; only when the context offers a sensor of the air's humidity.

The air's temperature, or humidity, is the mean of the latest reading of
each sensor of it in the house, by its timestamp; with none yet, each loop
holds as it was. Day and night are told by the run's clock, its day
counted from its start, as the controller's are: the runner's first
decision is at the run's start. The devices are named from the context by
what they do (`heats`, `dries`, `opens`, `moves_air`, the first of these a
device does), among those the principal's grants let it set; a device
that opens may be a door, which a benchmark that keeps its doors shut
does not grant. Each device is taken to start at its lowest level, as a
scenario with no controller starts them, and the plan is revised only when
a level changes. Its numbers are its settings, each with its default
(`ThermostatAndVentsSettings`). It draws nothing, so it takes no seed.
"""

from collections.abc import Iterable
from datetime import datetime
from typing import Annotated, Final, Self

from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.authorisation import Grant
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import (
    SECONDS_PER_DAY,
    CapabilityContext,
    DeviceControl,
    SourceKind,
    TimeOfDay,
)
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.plan import Asap, PlannedAction
from pydantic import BaseModel, ConfigDict, Field, JsonValue, PositiveFloat, model_validator

from greenhouse_sim.units import HOUR_S, PERCENT

# What each device does, as a context names it, in the order a device that
# does more than one is taken for the first.
HEATS: Final = "heats"
DRIES: Final = "dries"
OPENS: Final = "opens"
MOVES_AIR: Final = "moves_air"
ROLES: Final = (HEATS, DRIES, OPENS, MOVES_AIR)
# What it reads of the house's air.
TEMPERATURE: Final = ObservationType.AIR_TEMPERATURE_C
HUMIDITY: Final = ObservationType.RELATIVE_HUMIDITY_PCT
READS: Final = (TEMPERATURE, HUMIDITY)

# How far a vent opens, more than closed and at most fully open.
type OpenLevel = Annotated[float, Field(gt=0.0, le=1.0)]
# A relative humidity, in percent, short of saturation.
type HumidityPct = Annotated[float, Field(gt=0.0, lt=PERCENT)]


class ThermostatAndVentsSettings(BaseModel):
    """The rule's settings, each with its default: see each field. Refused
    when its night starts before its day, when its vents would close
    within the dead band of where its heater switches off, by day or by
    night, or when its humidity band reaches dry air or saturation."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    # Where its day and its night start, in seconds of the run's day: the
    # climate controller's, decision 0042's thermostat's.
    day_from_s: TimeOfDay = 7 * HOUR_S
    night_from_s: TimeOfDay = 19 * HOUR_S
    # The heating setpoints, by day and by night, in °C, and the band about
    # them, in K: the reference greenhouse's heating loop's.
    heating_day_c: float = 18.0
    heating_night_c: float = 16.0
    heating_band_c: PositiveFloat = 1.0
    # The venting setpoints, by day and by night, in °C, and the band below
    # them the vents close at, in K: those the controller's tests pair with
    # the heating setpoints above, 1.5 K clear of the dead band, and the
    # controller's default band.
    venting_day_c: float = 21.0
    venting_night_c: float = 19.0
    venting_band_c: PositiveFloat = 1.0
    # How far the vents open: fully, the rule's own choice.
    vents_open_to: OpenLevel = 1.0
    # The least gap between where the heater switches off and where the
    # vents close, in K: the controller's default.
    dead_band_c: PositiveFloat = 1.0
    # The relative humidity it dries to, in %, and the band about it: the
    # target the controller's tests dry to, and the controller's default band.
    humidity_pct: HumidityPct = 85.0
    humidity_band_pct: PositiveFloat = 5.0
    # How often it decides, in seconds of the run's clock: every minute, as
    # the controller's loops act within the minute. A house whose air alone
    # holds heat settles within minutes, so a rule held for five swings
    # past both edges of its band.
    decide_every_s: PositiveFloat = 60.0

    @model_validator(mode="after")
    def _a_day_between_two_nights(self) -> Self:
        if not self.day_from_s < self.night_from_s:
            raise ValueError("the rule's day starts before its night, in a run's day")
        return self

    @model_validator(mode="after")
    def _heating_and_venting_apart(self) -> Self:
        for by_day in (True, False):
            heater_off_c = self.heating_c(by_day) + self.heating_band_c / 2
            gap_c = self.venting_c(by_day) - self.venting_band_c - heater_off_c
            if gap_c < self.dead_band_c:
                period = "day" if by_day else "night"
                raise ValueError(
                    f"by {period}, the vents close {gap_c:.15g} °C above where the heater "
                    f"switches off, within the dead band of {self.dead_band_c:.15g} °C"
                )
        return self

    @model_validator(mode="after")
    def _its_humidity_band_within_reach(self) -> Self:
        half = self.humidity_band_pct / 2
        if not 0.0 < self.humidity_pct - half < self.humidity_pct + half < PERCENT:
            raise ValueError("the rule's humidity band lies between dry air and saturation")
        return self

    def by_day(self, time_of_day_s: float) -> bool:
        """Whether a time of the run's day, in seconds, falls in its day."""
        return self.day_from_s <= time_of_day_s < self.night_from_s

    def heating_c(self, by_day: bool) -> float:
        return self.heating_day_c if by_day else self.heating_night_c

    def venting_c(self, by_day: bool) -> float:
        return self.venting_day_c if by_day else self.venting_night_c

    def heating_at(self, reads_c: float, heating: bool, by_day: bool) -> bool:
        """Whether the heaters run from a moment the air reads `reads_c`,
        running or not until then."""
        setpoint_c = self.heating_c(by_day)
        if reads_c < setpoint_c - self.heating_band_c / 2:
            return True
        if reads_c > setpoint_c + self.heating_band_c / 2:
            return False
        return heating

    def venting_at(self, reads_c: float, venting: bool, by_day: bool) -> bool:
        """Whether the vents stand open from a moment the air reads
        `reads_c`, open or not until then."""
        setpoint_c = self.venting_c(by_day)
        if reads_c > setpoint_c:
            return True
        if reads_c < setpoint_c - self.venting_band_c:
            return False
        return venting

    def drying_at(self, reads_pct: float, drying: bool) -> bool:
        """Whether the dehumidifiers run from a moment the air's relative
        humidity reads `reads_pct`, running or not until then."""
        if reads_pct > self.humidity_pct + self.humidity_band_pct / 2:
            return True
        if reads_pct < self.humidity_pct - self.humidity_band_pct / 2:
            return False
        return drying


class ThermostatAndVents:
    """The rule, its devices and sensors from its context: see the module.
    Refused with settings its settings' model refuses, with a seed, and,
    as an episode starts, with no sensor of the house's air temperature."""

    identity: Final = PolicyIdentity(name="thermostat_and_vents", version="1")

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if seed is not None:
            raise ValueError("the rule draws nothing: it takes no seed")
        self.settings = ThermostatAndVentsSettings.model_validate(settings)

    @property
    def decide_every_s(self) -> float:
        return self.settings.decide_every_s

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        self._principal = context.principal
        self._sensors = {observed: _sensors_of(context, observed) for observed in READS}
        if not self._sensors[TEMPERATURE]:
            raise ValueError("the rule reads the house's air temperature: no sensor reads it")
        self._devices: dict[str, tuple[DeviceControl, str]] = {}
        for device in context.devices:
            role = next((role for role in ROLES if role in device.does), None)
            if role is None or not _may_set(context.grants, device.device_id):
                continue
            if role == DRIES and not self._sensors[HUMIDITY]:
                continue
            self._devices[device.device_id] = (device, role)
        self._levels = {device_id: device.low for device_id, (device, _) in self._devices.items()}
        self._changes = dict.fromkeys(self._devices, 0)
        self._readings: dict[ObservationType, dict[str, Observation]] = {
            observed: {} for observed in READS
        }
        self._start: datetime | None = None
        self._heating = self._venting = self._drying = False

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        if self._start is None:
            self._start = at
        self._read(delivered.observations)
        time_of_day_s = (at - self._start).total_seconds() % SECONDS_PER_DAY
        by_day = self.settings.by_day(time_of_day_s)
        reads_c = self._mean(TEMPERATURE)
        if reads_c is not None:
            self._heating = self.settings.heating_at(reads_c, self._heating, by_day)
            self._venting = self.settings.venting_at(reads_c, self._venting, by_day)
        reads_pct = self._mean(HUMIDITY)
        if reads_pct is not None:
            self._drying = self.settings.drying_at(reads_pct, self._drying)
        actions = []
        for device_id, (device, role) in self._devices.items():
            level = self._wanted(device, role)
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
        self._heating = self._venting = self._drying = False

    def _read(self, observations: Iterable[Observation]) -> None:
        """Keeps the latest reading of each of its sensors, by when it was
        taken, whatever order they were delivered in."""
        for reading in observations:
            sensor = reading.sensor_id
            kept = self._readings.get(reading.observation_type)
            if (
                sensor is None
                or kept is None
                or sensor not in self._sensors[reading.observation_type]
            ):
                continue
            last = kept.get(sensor)
            if last is None or reading.timestamp >= last.timestamp:
                kept[sensor] = reading

    def _mean(self, observed: ObservationType) -> float | None:
        """The mean of the latest reading of each of its sensors of one
        quantity; none if none has read yet."""
        values = [reading.value for reading in self._readings[observed].values()]
        return sum(values) / len(values) if values else None

    def _wanted(self, device: DeviceControl, role: str) -> float:
        """The level a device is to stand at from now, within its range:
        full while its loop is on, the vents at their settings' level, and
        its lowest while it is off."""
        on = {
            HEATS: self._heating,
            DRIES: self._drying,
            OPENS: self._venting,
            MOVES_AIR: self._venting,
        }[role]
        if not on:
            return device.low
        if role == OPENS:
            return min(max(self.settings.vents_open_to, device.low), device.high)
        return device.high


def _sensors_of(context: CapabilityContext, observed: ObservationType) -> frozenset[str]:
    """The house's sensors of one quantity, by their ids: those that
    observe it, an outside one's being a type of its own."""
    return frozenset(
        source.source_id
        for source in context.sources
        if source.kind == SourceKind.SENSOR
        and any(quantity.observation_type == observed for quantity in source.quantities)
    )


def _may_set(grants: Iterable[Grant], device_id: str) -> bool:
    """Whether a principal with `grants` may set a device's level."""
    return any(grant.allows(SetLevel(device_id=device_id, level=0.0)) for grant in grants)
