"""Evaluates GreenLight 2.0.7's own climate controls for Katzin (2021) on a
day of made-up inputs, and writes the heater's and the roof vents' levels to
`control_reference.json`: the expected values the conventional controller's
reference test (P25.6) holds it to.

    <its venv>/bin/python -I control_reference.py <output folder>

The venv is the one the crop's reference sets up
(`research/reproductions/vanthoor_katzin/reference/setup.sh`): GreenLight's
wheel, checked by its sha256. The model is GreenLight's own, loaded by its own
loader as its `main_vanthoor_2011.json` composes it, less the crop and the
weather: the greenhouse of Vanthoor (2011, chapter 8),
`greenhouse_vanthoor_2011_chapter_8.json`, then the controls,
`controls_katzin_2021.json`, both read from the installed wheel, then a CSV of
this script's inputs. The inputs' file gives the air's temperature and vapour
pressure (`tAir`, `vpAir`), which GreenLight's loader then takes as inputs in
place of its states, as it does for any state a data file names, with the day
switch (`isDay`), the outside temperature (`tOut`) and the sun (`iGlob`).
Every variable is then worked out by GreenLight's own evaluation
(`_compute_full_solution`, which a run calls once its states are solved), its
expressions as GreenLight formats them (numpy), at each input's moment, where
its linear interpolation of the inputs gives back each value as written. The
model's other states are held at their initial values; no control of the
heater or the vents reads them. No ODE is solved.

What it writes is GreenLight's output and the parameters' values it read,
each with its unit and the page of Katzin (2021) GreenLight cites for it: no
definition's text. Nothing in the repository imports GreenLight.
"""

import contextlib
import csv
import hashlib
import io
import json
import math
import sys
import tempfile
import types
from importlib import resources
from pathlib import Path
from typing import Any

import greenlight
import numpy as np
from greenlight._greenlight_internal import GreenLightInternal
from greenlight._load.core import load_model
from greenlight._solve.core import _compute_full_solution

VERSION = "2.0.7"
WHEEL_SHA256 = "67b24ac7138cea3cc91cbba801ba1a33114ff006921f28add4313817870eaf9e"
DEFINITIONS = "models/katzin_2021/definition/vanthoor_2011"
GREENHOUSE = "greenhouse_vanthoor_2011_chapter_8.json"
CONTROLS = "controls_katzin_2021.json"
STEP_S = 300
STEPS = 288  # a day, 00:00 to 23:55

INPUTS = ("tAir", "rh", "vpAir", "isDay", "tOut", "iGlob")
# What the heater and the roof vents follow, and the lines they are made of.
MATCHED = ("rhIn", "heatSetPoint", "uBoil", "heatMax", "ventHeat", "ventRh", "ventCold", "uRoof")
# What the controls set that this house has no equivalent of: the thermal
# screen's closure, and the side vents (none, so the door stays shut).
NOT_MATCHED = ("uThScr", "uSide")
# The controls' constants the heater's and the vents' lines use.
PARAMETERS = (
    "tSpDay",
    "tSpNight",
    "tHeatBand",
    "heatDeadZone",
    "ventHeatPband",
    "rhMax",
    "ventRhPband",
    "tVentOff",
    "ventColdPband",
    "mechAllowed",
    "mechDehumidPband",
)


def _between(start: float, end: float, at: float, first: float, last: float) -> float:
    """The line from `first` at hour `start` to `last` at hour `end`, at hour
    `at`."""
    return first + (last - first) * (at - start) / (end - start)


def _inputs(step: int) -> dict[str, float]:
    """The made-up day, at its `step`-th five minutes.

    The air's temperature crosses every line by night and by day, on both
    sides and through its middle, at steps that land on each band's edges
    and middle: before dawn it rises through the night's closure of the vents
    for the cold (16.5 to 17.5 °C) and its heating band (17.5 to 18.5 °C); in
    the morning it falls through the day's heating band (18.5 to 19.5 °C) and
    its closure for the cold (17.5 to 18.5 °C); by midday it rises through the
    day's venting band (24.5 to 28.5 °C) and stays hot; after dusk it falls
    through the night's venting band (23.5 to 27.5 °C). The humidity runs from
    saturated to dry and back, through 87 %, where venting for humidity
    starts, so that each of the vents' three lines is in turn the one that
    sets them. The day comes on over an hour at dawn, as GreenLight's hourly
    `isDay` does once interpolated, the air held between the night's setpoint
    and the day's; it goes off at once at dusk, as a reading of the sun every
    five minutes gives it."""
    h = step * STEP_S / 3600.0
    if h < 6.0:  # night, rising
        t_air, rh, is_day = 15.5 + 0.0625 * step, _between(0.0, 6.0, h, 100.0, 88.0), 0.0
    elif h < 7.0:  # dawn
        t_air, rh, is_day = 19.0, _between(6.0, 7.0, h, 88.0, 87.0), _between(6.0, 7.0, h, 0.0, 1.0)
    elif h < 9.0:  # a cold morning, falling
        t_air, rh, is_day = 20.0 - 0.125 * (step - 84), _between(7.0, 9.0, h, 87.0, 84.0), 1.0
    elif h < 15.0:  # a warm day, rising
        t_air, rh, is_day = 21.0 + 0.125 * (step - 108), _between(9.0, 15.0, h, 84.0, 60.0), 1.0
    elif h < 19.0:  # a hot afternoon
        t_air, rh, is_day = 31.0 - 0.0625 * (step - 180), _between(15.0, 19.0, h, 60.0, 70.0), 1.0
    else:  # dusk, and a warm evening, falling
        t_air, rh, is_day = 28.0 - 0.125 * (step - 228), _between(19.0, 24.0, h, 70.0, 99.0), 0.0
    # The outside, for the screen alone: 4 °C at 5 h to 14 °C at 15 h, across
    # the screen's day and night setpoints. The sun, which no line of the
    # heater or the vents reads but through `isDay`: up from 6 h to 19 h, at
    # 600 W m-2 at its height.
    if 5.0 <= h <= 15.0:
        t_out = 9.0 - 5.0 * math.cos(math.pi * (h - 5.0) / 10.0)
    else:
        t_out = 9.0 + 5.0 * math.cos(math.pi * ((h - 15.0) % 24.0) / 14.0)
    i_glob = 600.0 * math.sin(math.pi * (h - 6.0) / 13.0) if 6.0 < h < 19.0 else 0.0
    return {
        "tAir": round(t_air, 6),
        "rh": round(rh, 6),
        "isDay": round(is_day, 6),
        "tOut": round(t_out, 6),
        "iGlob": round(i_glob, 6),
    }


def _wheel_bytes(name: str) -> bytes:
    return resources.files(greenlight).joinpath(f"{DEFINITIONS}/{name}").read_bytes()


def _function(document: dict[str, Any], signature: str) -> str:
    """A function's definition in one of GreenLight's files, by its
    signature."""
    found: list[str] = []

    def walk(node: Any, name: str) -> None:
        if isinstance(node, dict):
            if "definition" in node:
                if name == signature:
                    found.append(str(node["definition"]))
                return
            for key, value in node.items():
                walk(value, key)

    walk(document, "")
    if len(found) != 1:
        raise SystemExit(f"{signature} is defined {len(found)} times")
    return found[0]


def _vapour_pressure(sat_vp: str, temperature: float, rh: float) -> float:
    """The vapour pressure at relative humidity `rh` and `temperature`, by
    GreenLight's own saturated vapour pressure (`satVp`)."""
    return (
        rh
        / 100.0
        * float(eval(sat_vp, {"__builtins__": {}}, {"exp": math.exp, "temp": temperature}))
    )


def _model(inputs_csv: Path, scratch: Path) -> GreenLightInternal:
    folder = resources.files(greenlight) / DEFINITIONS
    mdl = GreenLightInternal(
        base_path=str(folder),
        input_prompt=[str(folder / GREENHOUSE), CONTROLS, str(inputs_csv)],
        output_path=str(scratch / "unused.csv"),
    )
    with contextlib.redirect_stdout(io.StringIO()):
        load_model(mdl)
    return mdl


def _evaluate(mdl: GreenLightInternal, times: np.ndarray) -> None:
    """GreenLight's own evaluation of every variable at `times`, the model's
    states other than the inputs held at their initial values."""
    held = [np.full(times.shape, float(mdl.init[name])) for name in mdl.states]
    mdl.states_sol = types.SimpleNamespace(t=times, y=np.array(held))
    with np.errstate(all="ignore"):
        _compute_full_solution(mdl)


def _written(head: dict[str, Any], rows: list[dict[str, float]]) -> str:
    """The file: its head indented, then each moment's row on a line of its
    own, every number in full."""
    text = json.dumps(head, indent=2, ensure_ascii=False)
    lines = ",\n".join("    " + json.dumps(row) for row in rows)
    return text[:-2] + ',\n  "rows": [\n' + lines + "\n  ]\n}\n"


def main(folder: Path) -> None:
    if greenlight.__version__ != VERSION:
        raise SystemExit(f"GreenLight {greenlight.__version__}, not {VERSION}")
    greenhouse = json.loads(_wheel_bytes(GREENHOUSE))
    sat_vp = _function(greenhouse, "satVp(temp)")
    given = []
    for step in range(STEPS):
        made_up = _inputs(step)
        vp_air = _vapour_pressure(sat_vp, made_up["tAir"], made_up["rh"])
        given.append({"time_s": float(step * STEP_S), **made_up, "vpAir": vp_air})
    with tempfile.TemporaryDirectory() as scratch_name:
        scratch = Path(scratch_name)
        inputs_csv = scratch / "inputs.csv"
        columns = ("tAir", "vpAir", "isDay", "tOut", "iGlob")
        with inputs_csv.open("w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(("Time", *columns))
            for row in given:
                writer.writerow([repr(row["time_s"]), *(repr(row[name]) for name in columns)])
        mdl = _model(inputs_csv, scratch)
        for name in columns:
            if name in mdl.states or name not in mdl.input_data.columns:
                raise SystemExit(f"GreenLight did not take {name} as an input")
        times = mdl.input_data["Time"].to_numpy(dtype=float)
        _evaluate(mdl, times)
        solved = mdl.full_sol
        for name in columns:
            expected = np.array([row[name] for row in given], dtype=float)
            if not np.array_equal(solved[name].to_numpy(dtype=float), expected):
                raise SystemExit(f"GreenLight's {name} is not the input as written")
        outputs = {
            name: np.broadcast_to(solved[name].to_numpy(dtype=float), times.shape)
            for name in (*MATCHED, *NOT_MATCHED)
        }
        parameters = {
            name: {
                "value": float(mdl.variables[name]),
                "unit": mdl.var_units[name],
                "reference": mdl.var_refs[name],
            }
            for name in PARAMETERS
        }
    rows = [
        {
            **{name: row[name] for name in ("time_s", *INPUTS)},
            **{name: float(outputs[name][index]) for name in (*MATCHED, *NOT_MATCHED)},
        }
        for index, row in enumerate(given)
    ]
    head = {
        "greenlight": VERSION,
        "wheel_sha256": WHEEL_SHA256,
        "files": {
            f"{DEFINITIONS}/{GREENHOUSE}": hashlib.sha256(_wheel_bytes(GREENHOUSE)).hexdigest(),
            f"{DEFINITIONS}/{CONTROLS}": hashlib.sha256(_wheel_bytes(CONTROLS)).hexdigest(),
        },
        "evaluated_by": (
            "GreenLight's loader (greenlight._load.core.load_model) and its evaluation of every "
            "variable at given states and inputs (greenlight._solve.core._compute_full_solution), "
            "formatting_mode numpy; tAir and vpAir given as inputs, the other states at their "
            "initial values"
        ),
        "licence": "GreenLight is BSD 3-Clause Clear; this file holds its output, not its code",
        "step_s": STEP_S,
        "inputs": {
            "time_s": "seconds from the made-up day's midnight",
            "tAir": "the air's temperature, °C",
            "rh": "the air's relative humidity as made up, %; rhIn is GreenLight's from vpAir",
            "vpAir": "the air's vapour pressure, Pa, from rh by GreenLight's satVp",
            "isDay": "GreenLight's day switch, 0 by night, 1 by day",
            "tOut": "the outside air's temperature, °C, read only by the screen",
            "iGlob": "the sun outside, W m-2, read by no line of the heater's or the vents'",
        },
        "matched": list(MATCHED),
        "not_matched": list(NOT_MATCHED),
        "parameters": parameters,
    }
    (folder / "control_reference.json").write_text(_written(head, rows))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
