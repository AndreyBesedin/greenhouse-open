"""The economic controller's house model, fitted on the first benchmark's
tuning conditions (`collect.py`'s data), and its prediction error.

The model's structure is `greenhouse_sim.baselines.economic_nmpc.HouseModel`;
what is fixed in it is the house's description: its floor, its glass's law
in a wind at single glass's U, its three top-hung roof vents' size and
swing, the air's heat capacity, and the scales its maximum and absolute
value are smoothed at; and its heater's rated power, as the air's heat is
otherwise known only in proportion to its volume. Its seven other
parameters are fitted by least
squares: from every quarter hour's reading of the house's sensors, the
model is run for an hour under the levels the run gave and the weather to
come, and its temperature and relative humidity are compared with each of
the sensors' readings in that hour, the mean of the sensors read at each
moment, a temperature's error weighed against 0.2 K and a humidity's
against 2 %.

Its error is its predictions' over 6 hours from every quarter hour's
reading, root mean square, against the sensors' mean and against the
house's true air every minute: on each condition with the model fitted on
all four, and with it fitted on the other three.

    uv run python -m research.baselines.economic_nmpc.fit DATA_DIR [--out FILE]

writes the model, by default
`greenhouse_sim/greenhouse_sim/baselines/economic_nmpc.house.v1.json`.
"""

import argparse
import gzip
import json
import math
import sys
import time
from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path
from typing import Final

import numpy as np
from greenhouse_sim.baselines.economic_nmpc import (
    Air,
    FittedOn,
    HouseModel,
    Ops,
    PredictionError,
    Weather,
    humidity_ratio_g_kg,
    relative_humidity_pct,
)
from numpy.typing import NDArray
from scipy.optimize import least_squares

REPOSITORY: Final = Path(__file__).resolve().parents[3]
MODEL_FILE: Final = (
    REPOSITORY / "greenhouse_sim/greenhouse_sim/baselines/economic_nmpc.house.v1.json"
)
NUMPY: Final = Ops(tanh=np.tanh, exp=np.exp, log=np.log, sqrt=np.sqrt, sin=np.sin, fmin=np.minimum)
STEP_S: Final = 60.0
SAMPLE_S: Final = 300.0
QUARTER_S: Final = 900.0
FIT_HORIZON_S: Final = 3600.0
ERROR_HORIZON_S: Final = 21600.0
# What a residual is weighed against.
TEMPERATURE_SCALE_K: Final = 0.2
HUMIDITY_SCALE_PCT: Final = 2.0
# The house's description: fixed.
FIXED: Final = {
    # 12 m by 9.6 m.
    "floor_m2": 115.2,
    # Air at 1.2 kg/m³ and 1005 J/kg K.
    "air_heat_capacity_j_m3_k": 1206.0,
    # Its heater's rated power: fixed, as the air's heat is otherwise known
    # only in proportion to its volume, and the heater's power is what the
    # heat's price is paid on.
    "heater_w": 30000.0,
    # Single glass, 6 W/m²K in a 4 m/s wind, its outside film 5.8 + 4.1 v
    # W/m²K, as greenhouse glass is commonly taken.
    "glass_inner_resistance_m2k_w": 1.0 / 6.0 - 1.0 / (5.8 + 4.1 * 4.0),
    "film_still_w_m2k": 5.8,
    "film_per_wind_w_m2k": 4.1,
    # Three roof vents, each 4.0 by 0.8 m, swinging to 45°.
    "vent_count": 3,
    "vent_width_m": 4.0,
    "vent_height_m": 0.8,
    "vent_largest_angle_rad": math.pi / 4,
    "smooth_k": 0.1,
    "smooth_m_s": 1e-3,
}
# The fitted parameters, and where each starts: the house's description's
# values, or a guess.
FITTED: Final = {
    "air_volume_m3": 500.0,
    "glass_m2": 305.0,
    "leak_per_h": 0.25,
    "leak_per_h_per_m_s": 0.1,
    "vent_stack": 0.02,
    "vent_wind": 0.025,
    "sun_share": 0.5,
}

type Array = NDArray[np.float64]


@dataclass(frozen=True)
class Condition:
    """A condition's data, minute by minute from the run's start: the
    levels given, the weather to come, the sensors' mean at each sample
    moment, and the true air."""

    seed: int
    heater: Array
    vents: Array
    weather: tuple[Array, Array, Array, Array]
    measured_s: Array
    measured_temperature: Array
    measured_humidity: Array
    air_temperature: Array
    air_humidity: Array
    days: float


def _levels(changes: Sequence[Sequence[float]], minutes: int) -> Array:
    levels = np.zeros(minutes)
    for at_s, level in changes:
        levels[round(at_s / STEP_S) :] = level
    return levels


def read(path: Path) -> Condition:
    with gzip.open(path, "rt", encoding="utf-8") as file:
        data = json.load(file)
    end_s = float(data["end_s"])
    minutes = int(end_s // STEP_S)
    moments = np.arange(minutes) * STEP_S
    steps = {float(s): values for s, values in data["forecast"].items()}
    quarters = np.floor(moments / QUARTER_S) * QUARTER_S

    def weather(quantity: str) -> Array:
        return np.array([steps[q][quantity] for q in quarters])

    outside_c = weather("outside_air_temperature_c")
    outside_g_kg = np.asarray(
        humidity_ratio_g_kg(outside_c, weather("outside_relative_humidity_pct"), NUMPY)
    )
    by_moment: dict[str, dict[float, list[float]]] = {
        "air_temperature_c": {},
        "relative_humidity_pct": {},
    }
    for sensor in data["readings"].values():
        for taken_s, _, value in sensor["taken"]:
            by_moment[sensor["quantity"]].setdefault(taken_s, []).append(value)
    measured = sorted(set(by_moment["air_temperature_c"]) & set(by_moment["relative_humidity_pct"]))
    truth = data["truth"]
    return Condition(
        seed=int(data["seed"]),
        heater=_levels(data["levels"]["heater"], minutes),
        vents=_levels(data["levels"]["roof_vent_1"], minutes),
        weather=(
            outside_c,
            outside_g_kg,
            weather("outside_wind_speed_m_s"),
            weather("outside_global_radiation_w_m2"),
        ),
        measured_s=np.array(measured),
        measured_temperature=np.array(
            [np.mean(by_moment["air_temperature_c"][s]) for s in measured]
        ),
        measured_humidity=np.array(
            [np.mean(by_moment["relative_humidity_pct"][s]) for s in measured]
        ),
        air_temperature=np.array(truth["temperature_c"][:minutes]),
        air_humidity=np.array(truth["humidity_pct"][:minutes]),
        days=end_s / 86400.0,
    )


def model_of(parameters: dict[str, float], **described: object) -> HouseModel:
    fitted_on = described.get(
        "fitted_on",
        FittedOn(
            benchmark="climate-spring",
            benchmark_version=1,
            seeds=(),
            days=1.0,
            levels="",
            script="",
        ),
    )
    return HouseModel.model_validate(
        {
            "name": "economic_nmpc_house",
            "version": 1,
            "description": described.get("description", ""),
            "fitted_on": fitted_on,
            "errors": described.get("errors", ()),
            **FIXED,
            **parameters,
        }
    )


def predict(
    model: HouseModel, condition: Condition, horizon_s: float
) -> tuple[Array, Array, Array]:
    """The model's air from each quarter hour's reading, minute by minute
    over `horizon_s`: the starts, in minutes, and the temperature and
    relative humidity predicted at each minute after them (start, minute)."""
    horizon = int(horizon_s // STEP_S)
    total = len(condition.heater)
    starts_s = condition.measured_s[
        (condition.measured_s % QUARTER_S == 0) & (condition.measured_s / STEP_S + horizon <= total)
    ]
    measured = {s: n for n, s in enumerate(condition.measured_s)}
    starts = (starts_s / STEP_S).astype(int)
    index = np.array([measured[s] for s in starts_s])
    temperature = condition.measured_temperature[index]
    air = Air(
        temperature,
        np.asarray(humidity_ratio_g_kg(temperature, condition.measured_humidity[index], NUMPY)),
    )
    temperatures = np.empty((len(starts), horizon))
    humidities = np.empty((len(starts), horizon))
    for minute in range(horizon):
        at = starts + minute
        under = Weather(*(series[at] for series in condition.weather))
        air = model.step(
            air, condition.heater[at], condition.vents[at], under, duration_s=STEP_S, ops=NUMPY
        )
        temperatures[:, minute] = air.temperature_c
        humidities[:, minute] = relative_humidity_pct(air.temperature_c, air.humidity_g_kg, NUMPY)
    return starts, temperatures, humidities


def _against_sensors(
    condition: Condition, starts: Array, temperatures: Array, humidities: Array
) -> tuple[Array, Array]:
    """The predictions' errors at each moment the sensors read."""
    measured = {int(s // STEP_S): n for n, s in enumerate(condition.measured_s)}
    errors_t, errors_h = [], []
    horizon = temperatures.shape[1]
    for row, start in enumerate(starts):
        for minute in range(horizon):
            # The air after `minute + 1` minutes.
            n = measured.get(int(start) + minute + 1)
            if n is None:
                continue
            errors_t.append(temperatures[row, minute] - condition.measured_temperature[n])
            errors_h.append(humidities[row, minute] - condition.measured_humidity[n])
    return np.array(errors_t), np.array(errors_h)


def _against_air(
    condition: Condition, starts: Array, temperatures: Array, humidities: Array
) -> tuple[Array, Array]:
    """The predictions' errors against the true air, every minute."""
    after = starts[:, None] + np.arange(1, temperatures.shape[1] + 1)[None, :]
    inside = after < len(condition.air_temperature)
    return (
        (
            temperatures
            - condition.air_temperature[np.minimum(after, len(condition.air_temperature) - 1)]
        )[inside],
        (humidities - condition.air_humidity[np.minimum(after, len(condition.air_humidity) - 1)])[
            inside
        ],
    )


def residuals(model: HouseModel, conditions: Sequence[Condition]) -> Array:
    parts = []
    for condition in conditions:
        starts, temperatures, humidities = predict(model, condition, FIT_HORIZON_S)
        errors_t, errors_h = _against_sensors(condition, starts, temperatures, humidities)
        parts += [errors_t / TEMPERATURE_SCALE_K, errors_h / HUMIDITY_SCALE_PCT]
    return np.concatenate(parts)


def fit(conditions: Sequence[Condition]) -> dict[str, float]:
    names = list(FITTED)
    start = np.log([FITTED[name] for name in names])

    def misfit(x: Array) -> Array:
        values = dict(zip(names, np.exp(x).tolist(), strict=True))
        return residuals(model_of(values), conditions)

    found = least_squares(misfit, start, x_scale=1.0, diff_step=1e-4, max_nfev=400)
    return dict(zip(names, np.exp(found.x).tolist(), strict=True))


def rms(values: Array) -> float:
    return float(np.sqrt(np.mean(values**2)))


def errors(model: HouseModel, condition: Condition, *, fitted_with: bool) -> list[PredictionError]:
    starts, temperatures, humidities = predict(model, condition, ERROR_HORIZON_S)
    sensors = _against_sensors(condition, starts, temperatures, humidities)
    air = _against_air(condition, starts, temperatures, humidities)
    return [
        PredictionError(
            seed=condition.seed,
            fitted_with=fitted_with,
            against=against,
            temperature_k=round(rms(t), 3),
            humidity_pct=round(rms(h), 2),
        )
        for against, (t, h) in (("sensors", sensors), ("air", air))
    ]


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("data", type=Path)
    parser.add_argument("--out", type=Path, default=MODEL_FILE)
    args = parser.parse_args(argv)
    conditions = [read(path) for path in sorted(args.data.glob("condition-*.json.gz"))]
    seeds = tuple(c.seed for c in conditions)
    started = time.perf_counter()
    fitted = fit(conditions)
    print(f"fitted on {seeds} in {time.perf_counter() - started:.0f} s:")
    for name, value in fitted.items():
        print(f"  {name} = {value:.6g} (from {FITTED[name]:g})")
    model = model_of({name: round(value, 6) for name, value in fitted.items()})
    found = [e for c in conditions for e in errors(model, c, fitted_with=True)]
    for left_out in conditions if len(conditions) > 1 else ():
        others = [c for c in conditions if c is not left_out]
        alone = model_of(fit(others))
        found += errors(alone, left_out, fitted_with=False)
    for error in found:
        print(
            f"  seed {error.seed}, {'with' if error.fitted_with else 'without'} it, against "
            f"the {error.against}: {error.temperature_k} K, {error.humidity_pct} %"
        )
    days = {round(c.days, 6) for c in conditions}
    model = model_of(
        {name: round(value, 6) for name, value in fitted.items()},
        description=(
            "The first benchmark's house, climate-spring version 1, as the economic "
            "controller predicts it: fitted by research/baselines/economic_nmpc/fit.py on its "
            "tuning conditions, from the house's sensors and the weather to come, under levels "
            "drawn at random (collect.py)."
        ),
        fitted_on=FittedOn(
            benchmark="climate-spring",
            benchmark_version=1,
            seeds=seeds,
            days=days.pop() if len(days) == 1 else min(days),
            levels=(
                "the heater at a level drawn from 0 to 1 in tenths, and the three roof vents at "
                "one drawn from 0, 0.05, 0.1, 0.2, 0.3, 0.5, 0.75 and 1 (shut three times in "
                "ten), each draw held for 5 to 60 minutes; the fans off and the door shut"
            ),
            script="research/baselines/economic_nmpc/fit.py",
        ),
        errors=tuple(found),
    )
    args.out.write_text(model.model_dump_json(indent=2) + "\n", encoding="utf-8")
    print(f"written to {args.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
