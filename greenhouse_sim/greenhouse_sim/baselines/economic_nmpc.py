"""The published economic controller (P25.9, decision 0081): Panagopoulos
et al. (2025), "A cascaded economic model predictive control approach to
greenhouse climate control", IFAC-PapersOnLine 59(23), 443-448,
doi:10.1016/j.ifacol.2025.11.828, written from the paper (CC BY-NC-ND 4.0)
and adapted to the first benchmark's house. Its code is not copied: its
repository has no licence. An oracle, given the weather to come.

Two layers, as the paper's:

- **The rule layer** (its Sec. 3): the heater's level rises as the air
  falls below a heating line, and the roof vents' as it rises above a
  ventilation line or as its relative humidity rises above a humidity line,
  the vents taking the larger of the two through a smooth maximum. Each is
  its smoothed proportional control (its eqs 3 and 6, after Katzin 2021):
  1 % of full at the line and 99 % a band beyond it. Here every minute, on
  the air as estimated, each level rounded to a twentieth and given only
  when it differs from the level in force: the last carried out, as the
  outcomes delivered say. A level given at a decision the runner skipped,
  or refused, is so given again while it is still wanted.
- **The upper level** (its Sec. 4): every 15 minutes, the three lines over
  the next 6 hours in 15-minute steps that minimise what the house model
  predicts with the rule layer in the loop: the benchmark's priced score,
  the heat at its price and the air outside each goal's bounds at its
  penalty, and the paper's penalty on the lines' moves; the lines bounded
  as the paper bounds them, the ventilation line at most 30 K above the
  heating line and never below it. The first step's lines hold until the
  next solve. Solved by IPOPT through CasADi, the optional extra
  `greenhouse-sim[nmpc]` (`baselines.economic_nmpc_problem`).

What it reads (its information, *oracle*): the house's sensors of its air,
the mean of the latest reading of each, which the port delivers as often
as its episode says, every minute on the first benchmark and every five
minutes by default; between readings, the house model's prediction from
the last, under the levels given and the weather to come; and the weather
to come, every 15 minutes for the next 6 hours, the oracle's forecast.

The house model (`HouseModel`) is a file its settings name, which an
experiment names among its policy's files so that each record digests it:
the whole house's air as one volume, its temperature and humidity ratio,
exchanging heat with the outside through its glass, its leaks and its
vents, heated by its heater and the sun, fitted on the benchmark's tuning
conditions (`research/baselines/economic_nmpc/`). The rule layer and the
model are written once, for numbers and for CasADi's expressions (`Ops`).

Its departures from the paper, and its parameters with their sources, are
in its provenance file, `economic_nmpc.provenance.json`.
"""

import math
from collections.abc import Callable, Iterable
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
from typing import TYPE_CHECKING, Annotated, Any, Final, Literal, Self

from greenhouse_protocol.actions import SetLevel
from greenhouse_protocol.authorisation import Grant
from greenhouse_protocol.budget import InformationBudget
from greenhouse_protocol.context import (
    SECONDS_PER_DAY,
    CapabilityContext,
    DeviceControl,
    Goal,
    GoalSense,
    SourceKind,
)
from greenhouse_protocol.contracts.policy import Decision, Delivery, Keep, PolicyIdentity, Revise
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.forecast import Forecast
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.outcome import RAN, ActionOutcome
from greenhouse_protocol.plan import Asap, PlannedAction
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    NonNegativeFloat,
    PositiveFloat,
    PositiveInt,
    model_validator,
)

if TYPE_CHECKING:
    from greenhouse_sim.baselines.economic_nmpc_problem import Warm

# A number, an array of them, or a CasADi expression: what the rule layer
# and the house model are worked out on.
type Value = Any

# What it acts on and reads, as a context names them.
HEATS: Final = "heats"
OPENS: Final = "opens"
TEMPERATURE: Final = ObservationType.AIR_TEMPERATURE_C
HUMIDITY: Final = ObservationType.RELATIVE_HUMIDITY_PCT
READS: Final = (TEMPERATURE, HUMIDITY)
# The weather to come it reads.
OUTSIDE_TEMPERATURE: Final = ObservationType.OUTSIDE_AIR_TEMPERATURE_C
OUTSIDE_HUMIDITY: Final = ObservationType.OUTSIDE_RELATIVE_HUMIDITY_PCT
WIND: Final = ObservationType.OUTSIDE_WIND_SPEED_M_S
RADIATION: Final = ObservationType.OUTSIDE_GLOBAL_RADIATION_W_M2
WEATHER: Final = (OUTSIDE_TEMPERATURE, OUTSIDE_HUMIDITY, WIND, RADIATION)
# The units of the goals it keeps within bounds: the air's temperature and
# its relative humidity.
CELSIUS: Final = "°C"
PERCENT_UNIT: Final = "%"
SECONDS_PER_HOUR: Final = 3600.0
JOULES_PER_MJ: Final = 1e6
# The paper's smoothed proportional control: 1 % of full at its line, 99 %
# a band beyond it.
LN_100: Final = math.log(100.0)
# Moist air, as the simulator's psychrometrics carry it: Buck's (1996)
# saturation pressure over water, at standard atmospheric pressure.
ATMOSPHERE_PA: Final = 101_325.0
WATER_PER_AIR_G_KG: Final = 622.0
PERCENT: Final = 100.0
BUCK_ZERO_PA: Final = 611.21
BUCK_A: Final = 18.678
BUCK_B_C: Final = 234.5
BUCK_C_C: Final = 257.14
# A logistic, written with tanh: a half of one and the tanh of half its
# argument.
HALF: Final = 0.5
# How close a ratio is to a whole number to count as one.
WHOLE: Final = 1e-9
# A bound that holds nothing in, beyond any air's temperature or humidity.
NO_LIMIT: Final = 1e3
# The minute a goal's hours are checked at, s.
MINUTE_S: Final = 60.0
# The digits a level is rounded to after its step, so that its step's
# multiples are the same numbers whatever the arithmetic that made them.
LEVEL_DIGITS: Final = 12
# The first benchmark's penalties, EUR m⁻² per K·h or %·h, by goal: those of
# `climate-spring` version 1.
CLIMATE_SPRING_PENALTIES: Final = {
    "air-temperature-by-day": 0.03,
    "air-temperature-by-night": 0.03,
    "air-humidity": 0.005,
}
# The decisions whose levels it keeps, to carry its estimate of the air
# from its last readings: an hour's.
_KEPT_DECISIONS: Final = 60


@dataclass(frozen=True)
class Ops:
    """The functions the rule layer and the model are worked out with: the
    math module's for numbers, NumPy's for arrays, CasADi's for
    expressions."""

    tanh: Callable[[Value], Value]
    exp: Callable[[Value], Value]
    log: Callable[[Value], Value]
    sqrt: Callable[[Value], Value]
    sin: Callable[[Value], Value]
    fmin: Callable[[Value, Value], Value]


MATH: Final = Ops(
    tanh=math.tanh, exp=math.exp, log=math.log, sqrt=math.sqrt, sin=math.sin, fmin=min
)


# Moist air.


def saturation_pa(temperature_c: Value, ops: Ops = MATH) -> Value:
    """The vapour pressure air at `temperature_c` holds at saturation."""
    t = temperature_c
    return BUCK_ZERO_PA * ops.exp((BUCK_A - t / BUCK_B_C) * (t / (BUCK_C_C + t)))


def humidity_ratio_g_kg(temperature_c: Value, relative_pct: Value, ops: Ops = MATH) -> Value:
    """The grams of water a kilogram of air holds at a temperature and a
    relative humidity."""
    vapour = relative_pct / PERCENT * saturation_pa(temperature_c, ops)
    return WATER_PER_AIR_G_KG * vapour / (ATMOSPHERE_PA - vapour)


def relative_humidity_pct(temperature_c: Value, ratio_g_kg: Value, ops: Ops = MATH) -> Value:
    """The relative humidity of air at a temperature holding `ratio_g_kg`."""
    vapour = ratio_g_kg * ATMOSPHERE_PA / (WATER_PER_AIR_G_KG + ratio_g_kg)
    return PERCENT * vapour / saturation_pa(temperature_c, ops)


# The rule layer.


def smoothed(value: Value, line: Value, band: float, *, above: bool, ops: Ops = MATH) -> Value:
    """The paper's smoothed proportional control (its eq. 3), as a share of
    full from 0 to 1: 1 % at the line, a half at half a band beyond it, 99 %
    a band beyond it; beyond it above the line if `above`, as ventilation
    is, and below it otherwise, as heating is. Its logistic is written with
    tanh, which neither overflows nor loses its gradient far from the
    line."""
    beyond = value - line if above else line - value
    return HALF * (1.0 + ops.tanh(LN_100 / band * (beyond - band / 2)))


@dataclass(frozen=True)
class Lines:
    """The rule layer's three lines: heating and ventilation, in °C, and the
    highest relative humidity, in %."""

    heating_c: Value
    venting_c: Value
    humidity_pct: Value

    def rounded(self, digits: int) -> Lines:
        return Lines(
            round(float(self.heating_c), digits),
            round(float(self.venting_c), digits),
            round(float(self.humidity_pct), digits),
        )


class RuleLayer(BaseModel):
    """The rule layer's bands and the ventilation's scale, the paper's
    (its Table 1)."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    # The proportional bands: heating's and ventilation's, in K, and the
    # humidity's, in %.
    heating_band_k: PositiveFloat = 6.0
    venting_band_k: PositiveFloat = 5.0
    humidity_band_pct: PositiveFloat = 15.0
    # The ventilation's maximum, for temperature and for humidity alike, in
    # the paper's L m⁻² s⁻¹: the scale its smooth maximum (eq. 6) works at,
    # kept so that the maximum is as smooth as the paper's; a vent's level is
    # its share of it, at most fully open.
    venting_most: PositiveFloat = 7.5

    def heater_level(self, temperature_c: Value, lines: Lines, ops: Ops = MATH) -> Value:
        """The heater's level: full a band below the heating line."""
        return smoothed(temperature_c, lines.heating_c, self.heating_band_k, above=False, ops=ops)

    def vent_level(
        self, temperature_c: Value, humidity_pct: Value, lines: Lines, ops: Ops = MATH
    ) -> Value:
        """The vents' level: the smooth maximum of the ventilation the
        temperature and the humidity each ask for, in the paper's units (its
        eq. 6), as a share of its maximum, and at most fully open."""
        most = self.venting_most
        for_heat = most * smoothed(
            temperature_c, lines.venting_c, self.venting_band_k, above=True, ops=ops
        )
        for_water = most * smoothed(
            humidity_pct, lines.humidity_pct, self.humidity_band_pct, above=True, ops=ops
        )
        either = ops.log(ops.exp(for_heat) + ops.exp(for_water) - 1.0)
        return ops.fmin(either / most, 1.0)


# The house model.


@dataclass(frozen=True)
class Air:
    """The house's air: its temperature, in °C, and humidity ratio, in
    g/kg."""

    temperature_c: Value
    humidity_g_kg: Value


@dataclass(frozen=True)
class Weather:
    """The weather the house is under through a stretch: the outside air's
    temperature (°C) and humidity ratio (g/kg), the wind's speed (m/s) and
    the global radiation (W/m²)."""

    temperature_c: Value
    humidity_g_kg: Value
    wind_m_s: Value
    radiation_w_m2: Value


class FittedOn(BaseModel):
    """What a house model was fitted on: a benchmark's conditions, by their
    seeds, each run for so many days under levels drawn at random, by a
    script of the repository's."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    benchmark: str
    benchmark_version: PositiveInt
    seeds: tuple[int, ...]
    days: PositiveFloat
    levels: str
    script: str


class PredictionError(BaseModel):
    """How far a house model's predictions over its horizon stray, on one
    condition: the root mean square of the temperature's and the relative
    humidity's errors, from each quarter hour's reading over the next 6
    hours, under the levels given; against the sensors' mean it was fitted
    to and against the house's true air; on a condition it was fitted on,
    or one it was fitted without."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    seed: int
    fitted_with: bool
    against: Literal["sensors", "air"]
    temperature_k: NonNegativeFloat
    humidity_pct: NonNegativeFloat


class HouseModel(BaseModel):
    """The house's air as its controller predicts it: one well-mixed volume,
    its temperature and its humidity ratio, between two moments its levels
    and the weather hold.

    - **Its heat:** dT/dt = (E (T_out − T) + Q / c) / V, for its air's
      volume V and heat capacity c, the heat it is given Q, its heater's at
      its level and the sun's share of the global radiation on its floor, and
      its exchange E with the outside: through its glass, whose U falls with
      the wind's speed as its outside film does, through its leaks, more in a
      wind, and through its open vents, each of which exchanges by the stack
      effect over the air's temperature difference, or by the wind's
      turbulence, whichever is the more, through the aperture a top-hung
      vent's opening gives.
    - **Its water:** dw/dt = W (w_out − w) / V, its leaks and vents
      exchanging it with the outside's.

    Between two moments both are advanced exactly, as the simulator's whole
    house advances its own. Its maximum and its absolute value are smoothed,
    so that a solver's gradients are continuous."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    model_version: Literal[1] = 1
    name: str
    version: PositiveInt
    description: str
    # The house model it stands for.
    house_air: Literal["whole_house"] = "whole_house"
    fitted_on: FittedOn
    errors: tuple[PredictionError, ...] = ()
    # Its house's floor (m²), and its air's heat capacity (J m⁻³ K⁻¹).
    floor_m2: PositiveFloat
    air_heat_capacity_j_m3_k: PositiveFloat
    # Its glass's U in a wind: 1 / (inner_resistance + 1 / (film_still +
    # film_per_wind × wind)), W m⁻² K⁻¹.
    glass_inner_resistance_m2k_w: NonNegativeFloat
    film_still_w_m2k: PositiveFloat
    film_per_wind_w_m2k: NonNegativeFloat
    # Its vents: how many, each one's width and height (m), and how far each
    # swings open at full level (rad).
    vent_count: PositiveInt
    vent_width_m: PositiveFloat
    vent_height_m: PositiveFloat
    vent_largest_angle_rad: Annotated[float, Field(gt=0.0, le=math.pi / 2)]
    # The scales its absolute value (K) and its maximum (m/s) are smoothed at.
    smooth_k: PositiveFloat
    smooth_m_s: PositiveFloat
    # Fitted: its air's volume (m³), its heater's power at full level (W),
    # its glass's area (m²), its leaks, a share of its air an hour in still
    # air and more for each m/s of wind, each vent's exchange for each m² of
    # aperture by the stack effect (m s⁻¹ K⁻¹ᐟ²) and by the wind's
    # turbulence (m³ per m² of aperture for each m of wind), and the share
    # of the global radiation on its floor that heats its air.
    air_volume_m3: PositiveFloat
    heater_w: PositiveFloat
    glass_m2: NonNegativeFloat
    leak_per_h: NonNegativeFloat
    leak_per_h_per_m_s: NonNegativeFloat
    vent_stack: NonNegativeFloat
    vent_wind: NonNegativeFloat
    sun_share: NonNegativeFloat

    @model_validator(mode="after")
    def _a_vent_opens_within_its_frame(self) -> Self:
        if self.aperture_m2(1.0) > self.vent_width_m * self.vent_height_m:
            raise ValueError("a vent of the house model opens wider than its frame")
        return self

    def aperture_m2(self, level: Value, ops: Ops = MATH) -> Value:
        """One vent's open area at a level: the gap at its free edge and the
        triangles at its sides, as a top-hung vent's."""
        angle = level * self.vent_largest_angle_rad
        width, height = self.vent_width_m, self.vent_height_m
        return width * 2 * height * ops.sin(angle / 2) + height**2 * ops.sin(angle)

    def exchanges_m3_s(
        self, air: Air, vent_level: Value, weather: Weather, ops: Ops = MATH
    ) -> tuple[Value, Value]:
        """What the house exchanges with the outside, m³/s: of its heat,
        through its glass, its leaks and its vents; and of its water, through
        its leaks and vents."""
        wind = weather.wind_m_s
        u = 1.0 / (
            self.glass_inner_resistance_m2k_w
            + 1.0 / (self.film_still_w_m2k + self.film_per_wind_w_m2k * wind)
        )
        glass = self.glass_m2 * u / self.air_heat_capacity_j_m3_k
        leaks = (self.leak_per_h + self.leak_per_h_per_m_s * wind) / SECONDS_PER_HOUR
        leaks = leaks * self.air_volume_m3
        difference = air.temperature_c - weather.temperature_c
        stack = self.vent_stack * ops.sqrt(ops.sqrt(difference**2 + self.smooth_k**2))
        turbulence = self.vent_wind * wind
        either = (stack + turbulence + ops.sqrt((stack - turbulence) ** 2 + self.smooth_m_s**2)) / 2
        vents = self.vent_count * self.aperture_m2(vent_level, ops) * either
        return glass + leaks + vents, leaks + vents

    def heat_w(self, heater_level: Value, weather: Weather) -> Value:
        """The heat the house's air is given: its heater's, and the sun's."""
        return (
            self.heater_w * heater_level + self.sun_share * self.floor_m2 * weather.radiation_w_m2
        )

    def step(
        self,
        air: Air,
        heater_level: Value,
        vent_level: Value,
        weather: Weather,
        *,
        duration_s: float,
        ops: Ops = MATH,
    ) -> Air:
        """The air `duration_s` after `air`, its levels and the weather held."""
        heat, water = self.exchanges_m3_s(air, vent_level, weather, ops)
        settled = weather.temperature_c + self.heat_w(heater_level, weather) / (
            self.air_heat_capacity_j_m3_k * heat
        )
        volume = self.air_volume_m3
        temperature = settled + (air.temperature_c - settled) * ops.exp(-heat * duration_s / volume)
        humidity = weather.humidity_g_kg + (air.humidity_g_kg - weather.humidity_g_kg) * ops.exp(
            -water * duration_s / volume
        )
        return Air(temperature, humidity)


# Its settings.


class EconomicNmpcSettings(BaseModel):
    """The controller's settings, each with its default: see each field. Its
    prices are the first benchmark's, and a test holds them to it."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    # Its house model's file (`HouseModel`): a path, which an experiment
    # names among its policy's files.
    house_model: Annotated[str, Field(min_length=1)]
    # The heat's price, EUR per MJ given, and each goal's penalty for its
    # air outside its bounds, EUR m⁻² per unit-hour (K·h, %·h), by the
    # goal's id: those of the benchmark `climate-spring` version 1.
    heat_eur_mj: PositiveFloat = 0.02508
    penalties_eur_m2: dict[str, PositiveFloat] = Field(
        default_factory=lambda: dict(CLIMATE_SPRING_PENALTIES)
    )
    rules: RuleLayer = RuleLayer()
    # The lines' bounds: heating and ventilation, in °C, and humidity, in %;
    # and the most the ventilation line may stand above the heating line,
    # in K, at least where it does (the paper's eqs 8 and 9).
    heating_c: tuple[float, float] = (0.0, 35.0)
    venting_c: tuple[float, float] = (0.0, 35.0)
    humidity_pct: tuple[float, float] = (65.0, 95.0)
    dead_band_most_k: PositiveFloat = 30.0
    # The paper's weights (its Sec. 5): its heat's, per W m⁻² a step, and its
    # penalties on the lines' moves, the ventilation's, the heating's and the
    # humidity's, per K² or %² a step. Their ratio to the heat's is what is
    # kept: a move of a line costs what the paper's ratio says of heat, at
    # the heat's price.
    paper_heat_weight: PositiveFloat = 5715e-9
    paper_move_weights: tuple[NonNegativeFloat, NonNegativeFloat, NonNegativeFloat] = (
        1e-5,
        1e-6,
        1e-6,
    )
    # The lines' step and the time between solves, s, and how many steps
    # ahead it solves for: the paper's 15 minutes and 6 hours.
    line_step_s: PositiveFloat = 900.0
    horizon_steps: PositiveInt = 24
    # How often its rule layer decides, s: every minute, as the air settles
    # within minutes.
    decide_every_s: PositiveFloat = 60.0
    # The lines it starts from, before its first solve: heating at the
    # night's band's foot, ventilation at the day's band's top, humidity at
    # its limit.
    first_lines: tuple[float, float, float] = (15.0, 26.0, 90.0)
    # The digits its lines are rounded to, and the step its levels are, so
    # that a solver's last digits do not move a plan.
    line_digits: PositiveInt = 3
    level_step: Annotated[float, Field(gt=0.0, le=1.0)] = 0.05
    # The most iterations a solve takes: bounded by its work, never by its
    # time, so that an episode replays.
    most_iterations: PositiveInt = 200

    @model_validator(mode="after")
    def _its_line_step_a_whole_number_of_decisions(self) -> Self:
        steps = self.line_step_s / self.decide_every_s
        if abs(steps - round(steps)) > WHOLE:
            raise ValueError("its lines' step is a whole number of its decisions")
        return self

    @property
    def substeps(self) -> int:
        """Its rule layer's decisions in a step of its lines."""
        return round(self.line_step_s / self.decide_every_s)

    def move_eur_m2(self) -> tuple[float, float, float]:
        """What a line's move of 1 K or 1 % costs, EUR m⁻²: heating's,
        ventilation's and humidity's, as the paper's weights price it against
        its heat, a step's heat at the heat's price."""
        venting, heating, humidity = self.paper_move_weights
        per_w_m2 = self.heat_eur_mj * self.line_step_s / JOULES_PER_MJ / self.paper_heat_weight
        return (heating * per_w_m2, venting * per_w_m2, humidity * per_w_m2)

    def read_house_model(self) -> HouseModel:
        return HouseModel.model_validate_json(Path(self.house_model).read_text(encoding="utf-8"))


# Its goals, as a solve takes them.


@dataclass(frozen=True)
class Bound:
    """A goal's bounds at a moment, and its penalty for each unit-hour
    outside them, EUR m⁻²; no goal holds where its penalty is 0."""

    low: float
    high: float
    penalty: float


# Bounds that hold nothing in.
UNBOUNDED: Final = Bound(-NO_LIMIT, NO_LIMIT, 0.0)


@dataclass(frozen=True)
class Goals:
    """The goals it keeps the air within: the temperature's, each with its
    hours, and the relative humidity's, each with its penalty."""

    temperature: tuple[tuple[Goal, float], ...]
    humidity: tuple[tuple[Goal, float], ...]

    @classmethod
    def of(cls, goals: Iterable[Goal], penalties: dict[str, float]) -> Goals:
        """The context's goals: each kept within bounds is the air's
        temperature or its humidity, and priced by its settings; two of one
        quantity do not hold at once."""
        temperature: list[tuple[Goal, float]] = []
        humidity: list[tuple[Goal, float]] = []
        for goal in goals:
            if goal.sense != GoalSense.WITHIN:
                continue
            if goal.goal_id not in penalties:
                raise ValueError(f"its settings price no penalty for goal {goal.goal_id!r}")
            kept = {CELSIUS: temperature, PERCENT_UNIT: humidity}.get(goal.unit)
            if kept is None:
                raise ValueError(f"goal {goal.goal_id!r} is in {goal.unit}, not °C or %")
            kept.append((goal, penalties[goal.goal_id]))
        made = cls(tuple(temperature), tuple(humidity))
        for minute in range(round(SECONDS_PER_DAY / MINUTE_S)):
            for of in (made.temperature, made.humidity):
                if sum(_holds(goal, minute * MINUTE_S) for goal, _ in of) > 1:
                    raise ValueError("two of its goals of one quantity hold at once")
        return made

    def at(self, run_s: float) -> tuple[Bound, Bound]:
        """The temperature's bounds and the humidity's at a moment of the run,
        in seconds from its start, its local midnight."""
        time_of_day_s = run_s % SECONDS_PER_DAY
        return (
            _bound(self.temperature, time_of_day_s),
            _bound(self.humidity, time_of_day_s),
        )


def _holds(goal: Goal, time_of_day_s: float) -> bool:
    return goal.hours is None or goal.hours.holds_at(time_of_day_s)


def _bound(goals: tuple[tuple[Goal, float], ...], time_of_day_s: float) -> Bound:
    for goal, penalty in goals:
        if _holds(goal, time_of_day_s):
            low = -NO_LIMIT if goal.low is None else goal.low
            high = NO_LIMIT if goal.high is None else goal.high
            return Bound(low, high, penalty)
    return UNBOUNDED


# The controller.


@dataclass(frozen=True)
class Solve:
    """What a solve is given: the air now, the weather each step ahead, each
    rule decision's bounds ahead, the lines in force, and its first guess."""

    air: Air
    weather: tuple[Weather, ...]
    temperature: tuple[Bound, ...]
    humidity: tuple[Bound, ...]
    lines: Lines


class EconomicNmpc:
    """The controller: see the module. Refused with settings its settings'
    model refuses, with a house model that cannot be read, and with a seed;
    as an episode starts, without the weather to come, without a sensor of
    the house's air temperature and humidity, with a goal its settings do
    not price, and without CasADi."""

    identity: Final = PolicyIdentity(name="economic_nmpc", version="1")

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if seed is not None:
            raise ValueError("the controller draws nothing: it takes no seed")
        self.settings = EconomicNmpcSettings.model_validate(settings)
        self.model = self.settings.read_house_model()

    @property
    def decide_every_s(self) -> float:
        return self.settings.decide_every_s

    def start(self, context: CapabilityContext, budget: InformationBudget) -> None:
        settings = self.settings
        horizon_s = settings.horizon_steps * settings.line_step_s
        if not any(
            set(WEATHER) <= provider.quantities
            and provider.issued_every_s <= settings.line_step_s
            and provider.horizon_s >= horizon_s
            for provider in budget.forecasts
        ):
            raise ValueError(
                "the controller is given the weather to come: its outside air, wind and "
                f"radiation, every {settings.line_step_s:g} s for {horizon_s:g} s ahead"
            )
        self._sensors = {observed: _sensors_of(context, observed) for observed in READS}
        if not all(self._sensors.values()):
            raise ValueError("the controller reads the house's air temperature and humidity")
        self._goals = Goals.of(context.goals, settings.penalties_eur_m2)
        self._principal = context.principal
        granted = [d for d in context.devices if _may_set(context.grants, d.device_id)]
        self._heaters = [d for d in granted if HEATS in d.does]
        self._vents = [d for d in granted if OPENS in d.does and HEATS not in d.does]
        # The level of each device it has given, and the last carried out,
        # as the outcomes delivered say.
        self._sent: dict[str, float] = {d.device_id: d.low for d in (*self._heaters, *self._vents)}
        self._applied = dict(self._sent)
        self._changes = dict.fromkeys(self._sent, 0)
        # What it has read and given, and its estimate of the air.
        self._latest: dict[str, Observation] = {}
        self._newest_reading: datetime | None = None
        self._weather: dict[float, dict[ObservationType, float]] = {}
        self._given: list[tuple[float, float, float]] = []
        self._air: Air | None = None
        self._air_at_s = 0.0
        self._start: datetime | None = None
        self._lines = Lines(*settings.first_lines)
        self._solved: tuple[Lines, ...] = ()
        self._warm: Warm | None = None
        self.solves: list[tuple[float, bool, int]] = []
        # Built once a house model and settings, and kept in the process.
        from greenhouse_sim.baselines.economic_nmpc_problem import lines_problem

        self._problem = lines_problem(self.model, settings)

    def decide(self, at: datetime, delivered: Delivery) -> Decision:
        if self._start is None:
            self._start = at
        now_s = (at - self._start).total_seconds()
        self._read_weather(delivered.forecasts)
        read = self._read(delivered.observations)
        self._confirm(delivered.outcomes)
        self._estimate(now_s, read)
        if self._air is not None and self._due(now_s):
            self._solve(now_s, self._air)
        actions = []
        if self._air is not None:
            heat, vent = self._levels(self._air)
            for device in self._heaters:
                actions += self._set(device, heat)
            for device in self._vents:
                actions += self._set(device, vent)
        self._given.append((now_s, *self._in_force()))
        del self._given[:-_KEPT_DECISIONS]
        return Revise(actions=tuple(actions)) if actions else Keep()

    def stop(self) -> None:
        self._air = None

    # Reading.

    def _read(self, observations: Iterable[Observation]) -> bool:
        """Keeps the latest reading of each of its sensors, by when it was
        taken; whether any newer than those it had arrived."""
        newer = False
        for reading in observations:
            sensor = reading.sensor_id
            sensors = self._sensors.get(reading.observation_type)
            if sensor is None or sensors is None or sensor not in sensors:
                continue
            last = self._latest.get(sensor)
            if last is None or reading.timestamp >= last.timestamp:
                self._latest[sensor] = reading
                newer = True
        return newer

    def _mean(self, observed: ObservationType) -> float | None:
        values = [
            reading.value
            for sensor, reading in self._latest.items()
            if sensor in self._sensors[observed]
        ]
        return sum(values) / len(values) if values else None

    def _read_weather(self, forecasts: Iterable[Forecast]) -> None:
        assert self._start is not None
        for forecast in forecasts:
            if forecast.quantity in WEATHER:
                from_s = (forecast.valid_from - self._start).total_seconds()
                self._weather.setdefault(from_s, {})[forecast.quantity] = forecast.value

    def _weather_at(self, run_s: float) -> Weather | None:
        """The weather to come at a moment: its step's, or, past the last
        forecast, the last; none before any."""
        step = self.settings.line_step_s
        start = math.floor(run_s / step) * step
        known = [
            s for s, values in self._weather.items() if s <= start and len(values) == len(WEATHER)
        ]
        if not known:
            return None
        values = self._weather[max(known)]
        temperature = values[OUTSIDE_TEMPERATURE]
        return Weather(
            temperature_c=temperature,
            humidity_g_kg=humidity_ratio_g_kg(temperature, values[OUTSIDE_HUMIDITY]),
            wind_m_s=values[WIND],
            radiation_w_m2=values[RADIATION],
        )

    # The air, estimated.

    def _estimate(self, now_s: float, read: bool) -> None:
        """Its estimate of the air now: the sensors' mean as of their newest
        reading, when a newer one arrived, and the house model's prediction
        from it to now; otherwise its last estimate, carried on."""
        assert self._start is not None
        temperature, humidity = self._mean(TEMPERATURE), self._mean(HUMIDITY)
        if read and temperature is not None and humidity is not None:
            newest = max(reading.timestamp for reading in self._latest.values())
            self._air = Air(temperature, humidity_ratio_g_kg(temperature, humidity))
            self._air_at_s = min((newest - self._start).total_seconds(), now_s)
        if self._air is None:
            return
        self._air = self._carried(self._air, self._air_at_s, now_s)
        self._air_at_s = now_s

    def _carried(self, air: Air, from_s: float, to_s: float) -> Air:
        """The air carried from one moment to another by the house model,
        under the levels given and the weather to come, a decision's stretch
        at a time."""
        every = self.settings.decide_every_s
        moment = from_s
        while moment < to_s:
            until = min((math.floor(moment / every) + 1) * every, to_s)
            weather = self._weather_at(moment)
            if weather is None:
                return air
            heat, vent = self._given_at(moment)
            air = self.model.step(air, heat, vent, weather, duration_s=until - moment)
            moment = until
        return air

    def _given_at(self, run_s: float) -> tuple[float, float]:
        """The heater's and vents' levels in force at a moment."""
        for at_s, heat, vent in reversed(self._given):
            if at_s <= run_s:
                return heat, vent
        return 0.0, 0.0

    def _confirm(self, outcomes: Iterable[ActionOutcome]) -> None:
        """The levels in force as the outcomes delivered say: each device's
        last carried out. A level given at its last decision and not carried
        out, the decision skipped for its time or the action refused, is no
        longer taken for the level in force since that decision, and is given
        again if it is still wanted. An action given as soon as possible
        runs, or is refused, before the next decision's delivery."""
        for outcome in outcomes:
            action = outcome.action
            # A level of its own, a number: it never gives a device to its
            # own automatic control.
            if (
                outcome.status in RAN
                and isinstance(action, SetLevel)
                and action.device_id in self._applied
                and not isinstance(action.level, str)
            ):
                self._applied[action.device_id] = action.level
        if self._sent == self._applied:
            return
        self._sent = dict(self._applied)
        if self._given:
            since_s = self._given[-1][0]
            self._given[-1] = (since_s, *self._in_force())

    def _in_force(self) -> tuple[float, float]:
        heat = max((self._sent[d.device_id] for d in self._heaters), default=0.0)
        vent = max((self._sent[d.device_id] for d in self._vents), default=0.0)
        return heat, vent

    # The upper level.

    def _due(self, now_s: float) -> bool:
        step = self.settings.line_step_s
        return not self.solves or abs(now_s / step - round(now_s / step)) < WHOLE

    def _solve(self, now_s: float, air: Air) -> None:
        settings = self.settings
        steps, every = settings.horizon_steps, settings.decide_every_s
        weather = [self._weather_at(now_s + i * settings.line_step_s) for i in range(steps)]
        if any(w is None for w in weather):
            return
        bounds = [self._goals.at(now_s + (j + 1) * every) for j in range(steps * settings.substeps)]
        given = Solve(
            air=air,
            weather=tuple(w for w in weather if w is not None),
            temperature=tuple(b[0] for b in bounds),
            humidity=tuple(b[1] for b in bounds),
            lines=self._lines,
        )
        solved = self._problem.solve(given, self._warm)
        self.solves.append((now_s, solved is not None, self._problem.iterations))
        self._warm = None if solved is None else solved.warm
        if solved is not None:
            self._solved = solved.lines
        elif self._solved:
            # The paper's rule layer runs on: the lines solved last, a step on.
            self._solved = self._solved[1:] or self._solved[-1:]
        if self._solved:
            self._lines = self._solved[0].rounded(settings.line_digits)

    # The rule layer.

    def _levels(self, air: Air) -> tuple[float, float]:
        rules = self.settings.rules
        temperature = float(air.temperature_c)
        humidity = float(relative_humidity_pct(temperature, air.humidity_g_kg))
        heat = rules.heater_level(temperature, self._lines)
        vent = rules.vent_level(temperature, humidity, self._lines)
        return self._rounded(heat), self._rounded(vent)

    def _rounded(self, level: float) -> float:
        step = self.settings.level_step
        return round(min(max(round(level / step) * step, 0.0), 1.0), LEVEL_DIGITS)

    def _set(self, device: DeviceControl, level: float) -> list[PlannedAction]:
        level = min(max(level, device.low), device.high)
        if level == self._sent[device.device_id]:
            return []
        self._sent[device.device_id] = level
        self._changes[device.device_id] += 1
        return [
            PlannedAction(
                action_id=f"{device.device_id}_{self._changes[device.device_id]}",
                action=SetLevel(device_id=device.device_id, level=level),
                timing=Asap(),
                proposed_by=self._principal,
            )
        ]


def _sensors_of(context: CapabilityContext, observed: ObservationType) -> frozenset[str]:
    """The house's sensors of one quantity, by their ids."""
    return frozenset(
        source.source_id
        for source in context.sources
        if source.kind == SourceKind.SENSOR
        and any(quantity.observation_type == observed for quantity in source.quantities)
    )


def _may_set(grants: Iterable[Grant], device_id: str) -> bool:
    return any(grant.allows(SetLevel(device_id=device_id, level=0.0)) for grant in grants)
