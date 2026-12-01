"""Point sensors reading the air where they stand (P06.2).

A point sensor takes a sample every `cadence_s` of a run, from its start,
of one quantity of the air at its position, as the air's field samples it
there (`EnvironmentField.sample`): a temperature sensor its temperature, a
humidity sensor its relative humidity, a CO2 sensor its CO2, an anemometer
its speed, a PAR sensor the light on a level surface there (P08.6). A
quantity the field does not carry, as a field without the sun's light has
no PAR, is no reading at all: a gap is an absent record.

A weather station's instruments (P07.2) stand outside the house, and read
the weather instead, as it is at each sample: its air's temperature and
humidity, the wind's speed and the direction it blows from, and the
barometric pressure; and the sky's downward longwave and temperature and
the diffuse radiation (P24.2), where the weather gives them, and otherwise
nothing. Policies see their readings, never the weather itself.

A sensor errs as its configuration says (`Imperfections`, P06.3). Its
sample may drop out, and is then no reading; otherwise the truth there is
given its bias, its drift so far (linear in time since the run's start) and
Gaussian noise, rounded to its quantization step, and held within its
instrument's range, flagged `CLIPPED` where it was held; a wind vane's goes
round the compass instead. It is delivered
its latency after it was taken. Each sample's draws are seeded by the
scenario's seed, the sensor's identifier and the sample's index, so a
reading is the same however a run is asked for, two sensors never share
their noise, and adding one changes no other's readings.

Each reading becomes an observation (`greenhouse_protocol.Observation`):
the sensor that took it, the moment it was taken, the moment it was
delivered, its value and its quality. What the air really was there leaves
by another path, for evaluation only
(`greenhouse_sim.evaluation.sensor_truth`).
"""

import math
from collections.abc import Callable, Sequence
from datetime import datetime, timedelta
from functools import lru_cache
from typing import Final

import numpy as np
from greenhouse_protocol.enums import ObservationQuality, ObservationType, SourceType
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.provenance import RecordSource

from greenhouse_sim.core.rng import seeded_rng
from greenhouse_sim.domain.air import AirQuantity
from greenhouse_sim.domain.sensors import SensorKind
from greenhouse_sim.fields.field import EnvironmentField
from greenhouse_sim.records import observation_id
from greenhouse_sim.units import FULL_TURN_DEG, HOUR_S
from greenhouse_sim.weather.recorded import (
    DOWNWARD_LONGWAVE_RANGE_W_M2,
    GLOBAL_RADIATION_RANGE_W_M2,
    SKY_TEMPERATURE_RANGE_C,
)
from greenhouse_sim.weather.state import WeatherState
from greenhouse_sim.world.geometry import Vector3
from greenhouse_sim.world.sensors import Camera, Imperfections, PointSensor
from greenhouse_sim.world.site import bearing

# What each kind of point sensor reads of a field.
QUANTITIES: Final = {
    SensorKind.TEMPERATURE: AirQuantity.TEMPERATURE,
    SensorKind.HUMIDITY: AirQuantity.HUMIDITY,
    SensorKind.CO2: AirQuantity.CO2,
    SensorKind.AIR_SPEED: AirQuantity.VELOCITY,
    SensorKind.PAR: AirQuantity.PAR,
}
# What each of a weather station's instruments reads of the weather.
WEATHER_QUANTITIES: Final = {
    SensorKind.OUTSIDE_TEMPERATURE: "air_temperature_c",
    SensorKind.OUTSIDE_HUMIDITY: "relative_humidity_pct",
    SensorKind.WIND_SPEED: "wind_speed_m_s",
    SensorKind.WIND_DIRECTION: "wind_direction_deg",
    SensorKind.BAROMETRIC_PRESSURE: "barometric_pressure_hpa",
    SensorKind.DOWNWARD_LONGWAVE: "downward_longwave_w_m2",
    SensorKind.SKY_TEMPERATURE: "sky_temperature_c",
    SensorKind.DIFFUSE_RADIATION: "diffuse_radiation_w_m2",
}
# What each kind of point sensor reports itself as.
OBSERVATION_TYPES: Final = {
    SensorKind.TEMPERATURE: ObservationType.AIR_TEMPERATURE_C,
    SensorKind.HUMIDITY: ObservationType.RELATIVE_HUMIDITY_PCT,
    SensorKind.CO2: ObservationType.CO2_PPM,
    SensorKind.AIR_SPEED: ObservationType.AIR_SPEED_M_S,
    SensorKind.PAR: ObservationType.PAR_UMOL_M2_S,
    SensorKind.OUTSIDE_TEMPERATURE: ObservationType.OUTSIDE_AIR_TEMPERATURE_C,
    SensorKind.OUTSIDE_HUMIDITY: ObservationType.OUTSIDE_RELATIVE_HUMIDITY_PCT,
    SensorKind.WIND_SPEED: ObservationType.OUTSIDE_WIND_SPEED_M_S,
    SensorKind.WIND_DIRECTION: ObservationType.OUTSIDE_WIND_DIRECTION_DEG,
    SensorKind.BAROMETRIC_PRESSURE: ObservationType.OUTSIDE_BAROMETRIC_PRESSURE_HPA,
    SensorKind.DOWNWARD_LONGWAVE: ObservationType.OUTSIDE_DOWNWARD_LONGWAVE_W_M2,
    SensorKind.SKY_TEMPERATURE: ObservationType.OUTSIDE_SKY_TEMPERATURE_C,
    SensorKind.DIFFUSE_RADIATION: ObservationType.OUTSIDE_DIFFUSE_RADIATION_W_M2,
}

# The range each kind of instrument measures over: a reading beyond it is
# held at its end. The sky's and the diffuse light's instruments measure
# over what a recorded weather's values may be (`weather.recorded`).
MEASURING_RANGES: Final = {
    SensorKind.TEMPERATURE: (-40.0, 80.0),
    SensorKind.HUMIDITY: (0.0, 100.0),
    SensorKind.CO2: (0.0, 10_000.0),
    SensorKind.AIR_SPEED: (0.0, 30.0),
    SensorKind.PAR: (0.0, 3_000.0),
    SensorKind.OUTSIDE_TEMPERATURE: (-50.0, 60.0),
    SensorKind.OUTSIDE_HUMIDITY: (0.0, 100.0),
    SensorKind.WIND_SPEED: (0.0, 60.0),
    SensorKind.WIND_DIRECTION: (0.0, FULL_TURN_DEG),
    SensorKind.BAROMETRIC_PRESSURE: (500.0, 1_100.0),
    SensorKind.DOWNWARD_LONGWAVE: DOWNWARD_LONGWAVE_RANGE_W_M2,
    SensorKind.SKY_TEMPERATURE: SKY_TEMPERATURE_RANGE_C,
    SensorKind.DIFFUSE_RADIATION: GLOBAL_RADIATION_RANGE_W_M2,
}
# The kinds whose readings go round, rather than end.
GOING_ROUND: Final = frozenset({SensorKind.WIND_DIRECTION})

# The air at a moment of a run, in seconds from its start, and the weather.
type AirAt = Callable[[float], EnvironmentField]
type WeatherAt = Callable[[float], WeatherState]


def reads(
    sensor: PointSensor, field: EnvironmentField, outside: WeatherState | None = None
) -> float | None:
    """What the air at a sensor's position is, of the quantity it reads, or,
    for a weather station's, the weather `outside`; None if neither carries
    it."""
    if sensor.reads_the_weather():
        value = None if outside is None else getattr(outside, WEATHER_QUANTITIES[sensor.kind])
        return None if value is None else float(value)
    quantity = QUANTITIES.get(sensor.kind)
    if quantity is None:
        return None
    value = field.sample(quantity, sensor.position)
    if isinstance(value, Vector3):
        return math.sqrt(value.x**2 + value.y**2 + value.z**2)
    return value


def samples(sensor: PointSensor | Camera, until_s: float, from_s: float = 0.0) -> list[float]:
    """The moments a sensor takes its samples, or a camera its frames, from
    `from_s` to `until_s`, in seconds from the run's start: every
    `cadence_s`, counted from the start."""
    first = math.ceil(from_s / sensor.cadence_s)
    last = int(until_s // sensor.cadence_s)
    return [index * sensor.cadence_s for index in range(first, last + 1)]


def sample_index(sensor: PointSensor | Camera, moment_s: float) -> int:
    """Which of a sensor's samples it takes at `moment_s`, counted from the
    run's start: the index its draws are seeded by."""
    return round(moment_s / sensor.cadence_s)


def _draws(sensor: PointSensor, index: int, seed: int) -> np.random.Generator:
    return seeded_rng(seed, "sensor", sensor.sensor_id, index)


def drops(sensor: PointSensor, index: int, seed: int) -> bool:
    """Whether a sensor's `index`th sample drops out: its first draw
    (`erred`), so that it can be known without the air it would have read."""
    return bool(_draws(sensor, index, seed).uniform() < sensor.imperfections.dropout)


def erred(
    sensor: PointSensor, truth: float, moment_s: float, index: int, seed: int
) -> tuple[float, bool] | None:
    """What a sensor reports of `truth` at its `index`th sample, taken
    `moment_s` into the run, and whether it was held at its range's end; or
    None if the sample drops out."""
    imperfections: Imperfections = sensor.imperfections
    rng = _draws(sensor, index, seed)
    # Drawn in a fixed order, so that one imperfection's draw never moves
    # another's; the dropout's first (`drops`).
    dropped = rng.uniform() < imperfections.dropout
    noise = rng.normal(0.0, imperfections.noise_sd) if imperfections.noise_sd > 0 else 0.0
    if dropped:
        return None
    value = truth + imperfections.bias + imperfections.drift_per_hour * moment_s / HOUR_S + noise
    step = imperfections.quantization
    if step > 0:
        # Rounded to the step, and written to its own decimals.
        decimals = len(format(step, "f").rstrip("0").partition(".")[2])
        value = round(round(value / step) * step, decimals)
    if sensor.kind in GOING_ROUND:
        return bearing(value), False
    low, high = MEASURING_RANGES[sensor.kind]
    held = min(max(value, low), high)
    return held, held != value


def observe(
    sensors: Sequence[PointSensor],
    air_at: AirAt,
    until_s: float,
    *,
    start: datetime,
    greenhouse_id: str,
    run_id: str,
    seed: int = 0,
    clean: bool = False,
    weather_at: WeatherAt | None = None,
    from_s: float = 0.0,
    every_s: float | None = None,
    whenever_delivered: bool = False,
) -> list[Observation]:
    """Every reading `sensors` have delivered of the air by `until_s`, and of
    the weather, if a weather station reads it, from samples taken from
    `from_s` on, as observations, in the order they were delivered; as clean
    sensors would have read them, if `clean`. With `every_s`, only the
    samples taken at a multiple of it from the run's start: those a consumer
    following the run at that cadence receives, each the reading the whole
    log has then, its draws included. If `whenever_delivered`, every reading
    of a sample taken by `until_s`, however late it is delivered."""
    source = RecordSource(type=SourceType.SIMULATION, source_id=run_id)
    observations: list[Observation] = []
    # Moment by moment, each moment's air and weather worked out once for
    # every sensor sampling then: sensors share the run's clock, and a
    # moment's field costs far more to work out than to read. Each sample's
    # draws are its own (`erred`), so the order they are taken in changes
    # nothing.
    air_then = lru_cache(maxsize=1)(air_at)
    weather_then = None if weather_at is None else lru_cache(maxsize=1)(weather_at)
    taken_in_turn = sorted(
        (moment, order)
        for order, sensor in enumerate(sensors)
        for moment in samples(sensor, until_s, from_s)
        if every_s is None or moment % every_s == 0
    )
    for moment, order in taken_in_turn:
        sensor = sensors[order]
        observation_type = OBSERVATION_TYPES[sensor.kind]
        latency = 0.0 if clean else sensor.imperfections.latency_s
        index = sample_index(sensor, moment)
        if moment + latency > until_s and not whenever_delivered:
            continue
        outside = weather_then(moment) if weather_then is not None else None
        truth = reads(sensor, air_then(moment), outside)
        if truth is None:
            continue
        reported = (truth, False) if clean else erred(sensor, truth, moment, index, seed)
        if reported is None:
            continue
        value, held = reported
        taken = start + timedelta(seconds=moment)
        observations.append(
            Observation(
                observation_id=observation_id(sensor.sensor_id, taken, observation_type.value),
                greenhouse_id=greenhouse_id,
                plant_id=None,
                timestamp=taken,
                observation_type=observation_type,
                value=value,
                source=source,
                sensor_id=sensor.sensor_id,
                delivered_at=taken + timedelta(seconds=latency),
                quality=frozenset({ObservationQuality.CLIPPED}) if held else frozenset(),
            )
        )
    return sorted(observations, key=lambda o: (o.delivered_at or o.timestamp, o.sensor_id or ""))
