"""The economic controller's upper level (P25.9): the lines its rule layer
is given, over a horizon, as a nonlinear program solved by IPOPT through
CasADi, the optional extra `greenhouse-sim[nmpc]`. CasADi is imported when
a problem is first built, never when this module is: without the extra,
the rest of the simulator, and the controller's rule layer, run as they
do.

Its decisions are the three lines at each step of the horizon, and, at
each of the rule layer's decisions within it, how far the air stands below
its temperature goal's bounds, above them, and above its humidity limit:
slack variables, each at least 0 and at least the house model's predicted
excess, so that the program is smooth and its optimum is the priced
score's own (an exact penalty). Its cost is the heat the rule layer gives,
at the heat's price, each excess at its goal's penalty for as long as a
decision holds, and each line's move from the one before, squared, at the
price the paper's weights give it. Its constraints are the lines' bounds
and the ventilation line's place above the heating line (the paper's eqs
8 and 9).

The air is carried through the horizon a rule decision at a time, as the
policy runs: the rule layer's levels from the air at each decision, held
until the next, the house model advancing the air exactly under them and
the step's weather. Its first guess is the last solution, a step on, as the
paper's is; with none, the lines in force throughout.

A problem is built once for a house model and the settings, and kept in
the process (`lines_problem`): it holds nothing of an episode, so that an
episode solved after another solves as it does alone, and replays.

IPOPT's linear algebra runs on CasADi's own OpenBLAS where CasADi ships one
(its Linux and Windows wheels; on macOS it uses the system's Accelerate),
which by default shares its work among a thread for each core. On a loaded
machine, processes solving the same problem then came to solutions that
differed in their last bits. A solution's lines are rounded, so the
difference stayed hidden until a level landed on the other side of a
rounding. Then the decision changed, and the episode's record with it. The
solves also took longer, past the compute budget at times. Building a
problem sets that OpenBLAS to one thread, so that a solve gives the same
numbers in every process.
"""

import ctypes
import os
from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache
from pathlib import Path
from typing import Any, Final

import numpy as np
from numpy.typing import NDArray

from greenhouse_sim.baselines.economic_nmpc import (
    JOULES_PER_MJ,
    SECONDS_PER_HOUR,
    Air,
    EconomicNmpcSettings,
    HouseModel,
    Lines,
    Ops,
    Solve,
    Weather,
    relative_humidity_pct,
)

# The slack variables at each rule decision: below the temperature's
# bounds, above them, and above the humidity's limit.
SLACKS: Final = 3
# The lines at each step: heating, ventilation and humidity.
LINES: Final = 3
# What a step's weather is: the outside's temperature and humidity ratio,
# the wind's speed and the global radiation.
WEATHER_VALUES: Final = 4
# What a decision's temperature goal is: its low and high bounds and its
# penalty; and its humidity goal: its limit and its penalty.
TEMPERATURE_VALUES: Final = 3
HUMIDITY_VALUES: Final = 2
# A bound no slack or constraint reaches.
NO_BOUND: Final = float("inf")
# CasADi's own OpenBLAS, as its wheels name its files beside the package,
# and the threads it is given: see the module.
CASADI_OPENBLAS: Final = "libcasadi-tp-openblas*"
SOLVER_THREADS: Final = 1
# A library opened only if the process has it loaded already, so that the
# copy IPOPT runs on is the one found and no other is loaded beside it
# (where the platform can say so; Windows finds a loaded library by its
# path anyway).
ALREADY_LOADED: Final = getattr(os, "RTLD_NOLOAD", 0)

type Vector = NDArray[np.float64]


@dataclass(frozen=True)
class Warm:
    """A solution's variables and multipliers, a step on: the next solve's
    first guess."""

    x: Vector
    lam_x: Vector
    lam_g: Vector


@dataclass(frozen=True)
class Solved:
    """A solve's lines, a step's each through the horizon, and its next
    solve's first guess."""

    lines: tuple[Lines, ...]
    warm: Warm


class LinesProblem:
    """The upper level's program for one house model and its settings: see
    the module."""

    def __init__(self, model: HouseModel, settings: EconomicNmpcSettings) -> None:
        try:
            import casadi as ca
        except ImportError as missing:
            raise ImportError(
                "the economic controller solves its lines with CasADi: install the "
                "optional extra, greenhouse-sim[nmpc]"
            ) from missing
        self._ca: Any = ca
        self.settings = settings
        self.steps = steps = settings.horizon_steps
        self.substeps = substeps = settings.substeps
        decisions = steps * substeps
        every = settings.decide_every_s
        ops = Ops(tanh=ca.tanh, exp=ca.exp, log=ca.log, sqrt=ca.sqrt, sin=ca.sin, fmin=ca.fmin)
        rules = settings.rules

        lines = ca.SX.sym("lines", LINES * steps)
        slacks = ca.SX.sym("slacks", SLACKS * decisions)
        air_now = ca.SX.sym("air", 2)
        weather = ca.SX.sym("weather", WEATHER_VALUES * steps)
        temperature = ca.SX.sym("temperature", TEMPERATURE_VALUES * decisions)
        humidity = ca.SX.sym("humidity", HUMIDITY_VALUES * decisions)
        in_force = ca.SX.sym("in_force", LINES)
        heat_price = ca.SX.sym("heat_price")

        heat_cost = heat_price * model.heater_w * every / JOULES_PER_MJ / model.floor_m2
        hours = every / SECONDS_PER_HOUR
        air = Air(air_now[0], air_now[1])
        cost: Any = 0
        constraints = []
        for step in range(steps):
            under = Weather(*(weather[WEATHER_VALUES * step + n] for n in range(WEATHER_VALUES)))
            held = Lines(*(lines[LINES * step + n] for n in range(LINES)))
            for sub in range(substeps):
                k = step * substeps + sub
                humid = relative_humidity_pct(air.temperature_c, air.humidity_g_kg, ops)
                heat = rules.heater_level(air.temperature_c, held, ops)
                vent = rules.vent_level(air.temperature_c, humid, held, ops)
                cost += heat_cost * heat
                air = model.step(air, heat, vent, under, duration_s=every, ops=ops)
                below, above, wetter = (slacks[SLACKS * k + n] for n in range(SLACKS))
                low, high, penalty = (
                    temperature[TEMPERATURE_VALUES * k + n] for n in range(TEMPERATURE_VALUES)
                )
                limit, humid_penalty = (
                    humidity[HUMIDITY_VALUES * k + n] for n in range(HUMIDITY_VALUES)
                )
                constraints += [
                    below - (low - air.temperature_c),
                    above - (air.temperature_c - high),
                    wetter
                    - (relative_humidity_pct(air.temperature_c, air.humidity_g_kg, ops) - limit),
                ]
                cost += (penalty * (below + above) + humid_penalty * wetter) * hours
            constraints.append(held.venting_c - held.heating_c)
        moves = settings.move_eur_m2()
        before = [in_force[n] for n in range(LINES)]
        for step in range(steps):
            now = [lines[LINES * step + n] for n in range(LINES)]
            cost += sum(moves[n] * (now[n] - before[n]) ** 2 for n in range(LINES))
            before = now

        self._solver = ca.nlpsol(
            "economic_nmpc",
            "ipopt",
            {
                "x": ca.vertcat(lines, slacks),
                "p": ca.vertcat(air_now, weather, temperature, humidity, in_force, heat_price),
                "f": cost,
                "g": ca.vertcat(*constraints),
            },
            {
                "print_time": False,
                "ipopt": {
                    "print_level": 0,
                    "sb": "yes",
                    "max_iter": settings.most_iterations,
                    "warm_start_init_point": "yes",
                },
            },
        )
        # Building the solver loads IPOPT and the OpenBLAS it runs on.
        openblas = casadi_openblas(Path(ca.__file__).parent)
        if openblas is not None:
            openblas.openblas_set_num_threads(SOLVER_THREADS)
        line_low = [settings.heating_c[0], settings.venting_c[0], settings.humidity_pct[0]]
        line_high = [settings.heating_c[1], settings.venting_c[1], settings.humidity_pct[1]]
        self._lbx = np.array(line_low * steps + [0.0] * (SLACKS * decisions))
        self._ubx = np.array(line_high * steps + [NO_BOUND] * (SLACKS * decisions))
        per_step_low = [0.0] * (SLACKS * substeps) + [0.0]
        per_step_high = [NO_BOUND] * (SLACKS * substeps) + [settings.dead_band_most_k]
        self._lbg = np.array(per_step_low * steps)
        self._ubg = np.array(per_step_high * steps)
        # The last solve's iterations, and its cost, EUR m⁻².
        self.iterations = 0
        self.cost = 0.0

    def solve(self, given: Solve, warm: Warm | None = None) -> Solved | None:
        """The lines that minimise its cost from the air and weather given;
        none if IPOPT finds no optimum within its iterations."""
        steps, decisions = self.steps, self.steps * self.substeps
        if len(given.weather) != steps or len(given.temperature) != decisions:
            raise ValueError(f"a solve is given {steps} steps' weather and {decisions} bounds")
        parameters = np.concatenate(
            [
                [given.air.temperature_c, given.air.humidity_g_kg],
                [
                    value
                    for w in given.weather
                    for value in (w.temperature_c, w.humidity_g_kg, w.wind_m_s, w.radiation_w_m2)
                ],
                [value for b in given.temperature for value in (b.low, b.high, b.penalty)],
                [value for b in given.humidity for value in (b.high, b.penalty)],
                [given.lines.heating_c, given.lines.venting_c, given.lines.humidity_pct],
                [self.settings.heat_eur_mj],
            ]
        ).astype(float)
        if warm is None:
            in_force = [given.lines.heating_c, given.lines.venting_c, given.lines.humidity_pct]
            x0 = np.array(in_force * steps + [0.0] * (SLACKS * decisions), dtype=float)
            x0 = np.clip(x0, self._lbx, self._ubx)
            lam_x0 = np.zeros_like(x0)
            lam_g0 = np.zeros_like(self._lbg)
        else:
            x0, lam_x0, lam_g0 = warm.x, warm.lam_x, warm.lam_g
        found = self._solver(
            x0=x0,
            lam_x0=lam_x0,
            lam_g0=lam_g0,
            p=parameters,
            lbx=self._lbx,
            ubx=self._ubx,
            lbg=self._lbg,
            ubg=self._ubg,
        )
        stats = self._solver.stats()
        self.iterations = int(stats["iter_count"])
        self.cost = float(found["f"])
        if not stats["success"]:
            return None
        x = np.asarray(found["x"], dtype=float).ravel()
        solved = tuple(
            Lines(*(float(x[LINES * step + n]) for n in range(LINES))) for step in range(steps)
        )
        return Solved(
            lines=solved,
            warm=Warm(
                x=self._shifted(
                    x, [LINES * steps, SLACKS * decisions], [LINES, SLACKS * self.substeps]
                ),
                lam_x=self._shifted(
                    np.asarray(found["lam_x"], dtype=float).ravel(),
                    [LINES * steps, SLACKS * decisions],
                    [LINES, SLACKS * self.substeps],
                ),
                lam_g=self._shifted(
                    np.asarray(found["lam_g"], dtype=float).ravel(),
                    [len(self._lbg)],
                    [SLACKS * self.substeps + 1],
                ),
            ),
        )

    @staticmethod
    def _shifted(values: Vector, blocks: Sequence[int], per_step: Sequence[int]) -> Vector:
        """A vector of blocks, each of the horizon's steps in turn, a step
        on: each block's first step dropped and its last repeated."""
        parts = []
        at = 0
        for size, step in zip(blocks, per_step, strict=True):
            block = values[at : at + size]
            parts.append(np.concatenate([block[step:], block[-step:]]))
            at += size
        return np.concatenate(parts)


def casadi_openblas(casadi_directory: Path) -> ctypes.CDLL | None:
    """The OpenBLAS that CasADi, imported from a directory, runs IPOPT on,
    as the process has it loaded; none where CasADi ships none, or has not
    loaded it yet."""
    for path in sorted(casadi_directory.glob(CASADI_OPENBLAS)):
        try:
            library = ctypes.CDLL(str(path), mode=ALREADY_LOADED)
        except OSError:
            continue
        if hasattr(library, "openblas_set_num_threads"):
            return library
    return None


@cache
def _built(model: str, settings: str) -> LinesProblem:
    return LinesProblem(
        HouseModel.model_validate_json(model), EconomicNmpcSettings.model_validate_json(settings)
    )


def lines_problem(model: HouseModel, settings: EconomicNmpcSettings) -> LinesProblem:
    """The problem for a house model and settings, built once in the
    process."""
    return _built(model.model_dump_json(), settings.model_dump_json())
