"""AGC4's Reference compartment's setpoints by hour of the day, over the
period its README states, read through the dataset's adapter with their
gaps counted: the grower's practice baseline's table (P25.8).

    python -m research.baselines.agc4_reference_setpoints.setpoints [--data-dir DIR] \\
        > greenhouse_sim/greenhouse_sim/baselines/agc4_reference_setpoints.json

It reads the 2024 time-series archive where `greenhouse-data prepare wur
agc4-2024 --profile dev` put it, checked against its manifest's checksum,
and the Reference compartment's file through the adapter
(`greenhouse_adapters.wur.agc4_challenge_2024.timeseries.parse_timeseries`),
which writes no observation for an empty cell. At each of the period's
moments, five minutes apart, each of the three setpoints has the value the
adapter gives for it, or a gap. Its coverage is counted first, against the
rule its README states; if the rule is broken it says how, writes the
coverage alone, and exits 1. Otherwise it writes, for each hour of the
local day, each setpoint's median over the period's moments within that
hour, and how many of them are gaps.

The archive is fetched, never committed (CC BY 4.0, Wageningen University
& Research, via 4TU.ResearchData); what is committed is this table,
derived from it, with its attribution and its changes.
"""

import argparse
import io
import json
import statistics
import sys
import zipfile
from collections.abc import Iterable, Sequence
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Final

from greenhouse_adapters.manifests import load_manifest
from greenhouse_adapters.storage.layout import DataDirectory
from greenhouse_adapters.wur.agc4_challenge_2024.compartments import COMPARTMENTS
from greenhouse_adapters.wur.agc4_challenge_2024.timeseries import parse_timeseries
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.observation import Observation

from research.validation.agc4.archives import (
    CHALLENGE,
    CHALLENGE_ARCHIVE,
    archive_path,
    members,
    provenance,
)

# The period, as the README states it: seven local days at UTC+02:00, the
# clocks' summer offset, which held until 03:00 on 27 October.
LOCAL: Final = timezone(timedelta(hours=2))
PERIOD_START: Final = datetime(2024, 10, 20, tzinfo=LOCAL)
PERIOD_END: Final = datetime(2024, 10, 27, tzinfo=LOCAL)
STEP: Final = timedelta(minutes=5)
HOUR: Final = timedelta(hours=1)
HOURS_A_DAY: Final = 24
REFERENCE: Final = COMPARTMENTS["3.06"]
# The setpoints, by the table's names for them.
SETPOINTS: Final = {
    "heating_c": ObservationType.HEATING_TEMPERATURE_SETPOINT_C,
    "venting_c": ObservationType.VENTILATION_TEMPERATURE_SETPOINT_C,
    "humidity_deficit_g_m3": ObservationType.HUMIDITY_DEFICIT_SETPOINT_G_M3,
}
# The coverage rule, as the README states it: the proxy waits if a
# setpoint misses more than this share of the period's moments, or has a
# value at less than this share of any hour of the day's.
MOST_MISSING_SHARE: Final = 0.10
LEAST_HOUR_SHARE: Final = 0.5
DIGITS: Final = 6
TABLE_VERSION: Final = 1
# Who made the dataset, as its DataCite record names them, and its title,
# for its attribution as CC BY 4.0 asks.
CREATORS: Final = (
    "Maree, S., Zhang, P., van Marrewijk, B. M., de Zwart, H. F., Bijlaard, M. and Hemming, S."
)
TITLE: Final = "4th Autonomous Greenhouse Challenge: Dwarf Tomato Timeseries and Images"
LICENCE_ADDRESS: Final = "https://creativecommons.org/licenses/by/4.0/"


@dataclass(frozen=True)
class Period:
    """A span of local time, its moments `step` apart from its start, its
    end left out."""

    start: datetime
    end: datetime
    step: timedelta = STEP

    def moments(self) -> list[datetime]:
        count = (self.end - self.start) // self.step
        return [self.start + index * self.step for index in range(count)]


@dataclass(frozen=True)
class HourOfDay:
    """An hour of the local day: each setpoint's median over the period's
    moments within it that have a value, none if none has, and how many of
    its moments are gaps."""

    hour: int
    medians: dict[str, float | None]
    gaps: dict[str, int]


@dataclass(frozen=True)
class Table:
    """The setpoints of a period by hour of its local day, with their gaps:
    over the whole period, and by hour."""

    period: Period
    gaps: dict[str, int]
    hours: list[HourOfDay]

    def refusals(self) -> list[str]:
        """How the coverage rule is broken, if it is: a setpoint missing
        more than its share of the period's moments, or too much of one hour
        of the day's."""
        moments = len(self.period.moments())
        per_hour = moments / HOURS_A_DAY
        found = []
        for name in SETPOINTS:
            share = self.gaps[name] / moments
            if share > MOST_MISSING_SHARE:
                found.append(f"{name} misses {share:.1%} of the period's {moments} moments")
            for hour in self.hours:
                filled = (per_hour - hour.gaps[name]) / per_hour
                if filled < LEAST_HOUR_SHARE:
                    found.append(
                        f"{name} has a value at {filled:.0%} of hour {hour.hour}'s moments"
                    )
        return found


def setpoint_table(observations: Iterable[Observation], period: Period) -> Table:
    """The setpoints the observations give at the period's moments, by hour
    of the period's local day, with their gaps. An observation of another
    kind, or outside the period, is not read; one of a setpoint inside it,
    off its moments or given twice at one, is refused."""
    moments = period.moments()
    on = set(moments)
    kinds = {kind: name for name, kind in SETPOINTS.items()}
    values: dict[str, dict[datetime, float]] = {name: {} for name in SETPOINTS}
    for observation in observations:
        name = kinds.get(observation.observation_type)
        at = observation.timestamp
        if name is None or not period.start <= at < period.end:
            continue
        if at not in on:
            raise ValueError(f"{name} at {at.isoformat()} is off the period's five-minute moments")
        if at in values[name]:
            raise ValueError(f"{name} is given twice at {at.isoformat()}")
        values[name][at] = observation.value
    hours = []
    for hour in range(HOURS_A_DAY):
        within = [at for at in moments if at.astimezone(period.start.tzinfo).hour == hour]
        medians: dict[str, float | None] = {}
        gaps: dict[str, int] = {}
        for name, given in values.items():
            held = [given[at] for at in within if at in given]
            medians[name] = statistics.median(held) if held else None
            gaps[name] = len(within) - len(held)
        hours.append(HourOfDay(hour=hour, medians=medians, gaps=gaps))
    total = {name: len(moments) - len(given) for name, given in values.items()}
    return Table(period=period, gaps=total, hours=hours)


def reference_observations(archive: Path) -> list[Observation]:
    """Every observation the adapter gives of the Reference compartment's
    file in the archive."""
    with zipfile.ZipFile(archive) as opened:
        member = next(
            name for name in members(opened) if name.endswith(REFERENCE.timeseries_member)
        )
        text = opened.read(member).decode("utf-8")
    return list(parse_timeseries(io.StringIO(text), REFERENCE))


def written(table: Table, source: dict[str, object]) -> dict[str, object]:
    """The table as its file holds it: its source and attribution, its
    period, its coverage against the rule, and, unless the rule is broken,
    each hour's medians and gaps."""
    moments = len(table.period.moments())
    refusals = table.refusals()
    out: dict[str, object] = {
        "table_version": TABLE_VERSION,
        "source": {
            **source,
            "citation": f"{CREATORS} (2025), {TITLE}, version 1, 4TU.ResearchData",
            "licence_address": LICENCE_ADDRESS,
            "file": REFERENCE.timeseries_member,
            "compartment": f"{REFERENCE.number} ({REFERENCE.team})",
            "read_by": "greenhouse_adapters.wur.agc4_challenge_2024.timeseries.parse_timeseries",
            "changes": (
                "Derived: each setpoint's median by hour of the local day over the period, and"
                " its gaps counted; no row of the file is copied"
            ),
            "made_by": "python -m research.baselines.agc4_reference_setpoints.setpoints",
        },
        "period": {
            "start": table.period.start.isoformat(),
            "end": table.period.end.isoformat(),
            "step_s": table.period.step.total_seconds(),
            "moments": moments,
        },
        "rule": {"most_missing_share": MOST_MISSING_SHARE, "least_hour_share": LEAST_HOUR_SHARE},
        "coverage": {
            name: {"gaps": gaps, "missing_share": round(gaps / moments, DIGITS)}
            for name, gaps in table.gaps.items()
        },
        "refusals": refusals,
    }
    if not refusals:
        out["hours"] = [
            {
                "hour": hour.hour,
                **{name: hour.medians[name] for name in SETPOINTS},
                "gaps": hour.gaps,
            }
            for hour in table.hours
        ]
    return out


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--data-dir", type=Path, default=None, help="override GREENHOUSE_DATA_DIR")
    arguments = parser.parse_args(argv)
    archive = archive_path(DataDirectory(arguments.data_dir), CHALLENGE, CHALLENGE_ARCHIVE)
    table = setpoint_table(reference_observations(archive), Period(PERIOD_START, PERIOD_END))
    out = written(table, provenance(load_manifest(CHALLENGE), CHALLENGE_ARCHIVE))
    print(json.dumps(out, indent=2, ensure_ascii=False))
    for refusal in table.refusals():
        print(refusal, file=sys.stderr)
    return 1 if table.refusals() else 0


if __name__ == "__main__":
    sys.exit(main())
