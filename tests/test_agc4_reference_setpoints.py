"""AGC4's Reference compartment's setpoints by hour of the day (P25.8): the
table the grower's practice baseline drives the conventional controller's
rules with, its gaps counted, from miniature archives shaped as the real
one; and, where the real archive is at hand, the packaged table is the
adapter's setpoints over its period, its reference test."""

import json
import zipfile
from datetime import UTC, datetime, timedelta
from importlib.resources import files
from pathlib import Path
from typing import Final

import pytest
from greenhouse_adapters.manifests import load_manifest
from greenhouse_adapters.storage.layout import DataDirectory
from greenhouse_protocol.enums import ObservationType, SourceType
from greenhouse_protocol.observation import Observation
from greenhouse_protocol.provenance import RecordSource

from research.baselines.agc4_reference_setpoints import setpoints
from research.baselines.agc4_reference_setpoints.setpoints import (
    LOCAL,
    PERIOD_END,
    PERIOD_START,
    Period,
    reference_observations,
    setpoint_table,
)
from research.validation.agc4.archives import CHALLENGE, CHALLENGE_ARCHIVE, archive_path, provenance

HEATING: Final = ObservationType.HEATING_TEMPERATURE_SETPOINT_C
VENTING: Final = ObservationType.VENTILATION_TEMPERATURE_SETPOINT_C
DEFICIT: Final = ObservationType.HUMIDITY_DEFICIT_SETPOINT_G_M3
# Two hours of the stated period's first day, local time: 24 moments.
TWO_HOURS: Final = Period(PERIOD_START, PERIOD_START + timedelta(hours=2))
PACKAGED: Final = "agc4_reference_setpoints.json"


def _at(minutes: int) -> datetime:
    """A moment of the period, in UTC, as the adapter's may be."""
    return (PERIOD_START + timedelta(minutes=minutes)).astimezone(UTC)


def _observation(kind: ObservationType, minutes: int, value: float) -> Observation:
    return Observation(
        observation_id=f"{kind}-{minutes}",
        greenhouse_id="wur_agc4_2024",
        compartment_id="3.06",
        plant_id=None,
        timestamp=_at(minutes),
        observation_type=kind,
        value=value,
        source=RecordSource(type=SourceType.IMPORTED_DATA, source_id="agc4"),
    )


def test_each_hours_setpoint_is_its_median_with_its_gaps_counted() -> None:
    """Over two hours: the heating setpoint 18 °C at ten of hour 0's twelve
    moments, two gaps; and in hour 1, 19 °C at six moments and 20 °C at six,
    so its median is 19.5. The ventilation setpoint, only at 00:00 and
    01:00: one value an hour, eleven gaps each. The humidity deficit, never:
    24 gaps and no median. Hours outside the period have no moments, so
    no median and no gaps. An air temperature, and a setpoint before the
    period or at its end, are not read."""
    observations = [
        *(_observation(HEATING, 5 * n, 18.0) for n in range(10)),
        *(_observation(HEATING, 60 + 5 * n, 19.0 if n % 2 else 20.0) for n in range(12)),
        _observation(VENTING, 0, 20.0),
        _observation(VENTING, 60, 21.5),
        _observation(ObservationType.AIR_TEMPERATURE_C, 0, 40.0),
        _observation(HEATING, -5, 99.0),
        _observation(DEFICIT, 120, 9.0),
    ]

    table = setpoint_table(observations, TWO_HOURS)

    assert [hour.medians for hour in table.hours[:2]] == [
        {"heating_c": 18.0, "venting_c": 20.0, "humidity_deficit_g_m3": None},
        {"heating_c": 19.5, "venting_c": 21.5, "humidity_deficit_g_m3": None},
    ]
    assert [hour.gaps for hour in table.hours[:2]] == [
        {"heating_c": 2, "venting_c": 11, "humidity_deficit_g_m3": 12},
        {"heating_c": 0, "venting_c": 11, "humidity_deficit_g_m3": 12},
    ]
    assert table.gaps == {"heating_c": 2, "venting_c": 22, "humidity_deficit_g_m3": 24}
    assert all(hour.gaps == dict.fromkeys(hour.gaps, 0) for hour in table.hours[2:])
    assert all(set(hour.medians.values()) == {None} for hour in table.hours[2:])


def test_a_setpoint_off_its_moments_or_given_twice_is_refused() -> None:
    off = _observation(HEATING, 0, 18.0).model_copy(
        update={"timestamp": _at(0) + timedelta(minutes=2)}
    )
    with pytest.raises(ValueError, match="off the period's five-minute moments"):
        setpoint_table([_observation(HEATING, 5, 18.0), off], TWO_HOURS)
    with pytest.raises(ValueError, match="given twice"):
        setpoint_table([_observation(HEATING, 5, 18.0)] * 2, TWO_HOURS)


def test_the_rule_waits_on_a_setpoint_too_often_missing() -> None:
    """Over a day, 288 moments: the heating setpoint missing every ninth,
    32 of them, 11.1 % and more than a tenth, though no more than two of
    any hour's twelve; the ventilation setpoint missing 7 of hour 5's 12,
    so that only 42 % of that hour has a value, though it misses 2.4 % of
    the day; the humidity deficit at every moment."""
    day = Period(PERIOD_START, PERIOD_START + timedelta(days=1))
    observations = [
        *(_observation(HEATING, 5 * n, 18.0) for n in range(288) if n % 9),
        *(_observation(VENTING, 5 * n, 20.0) for n in range(288) if not 60 <= n < 67),
        *(_observation(DEFICIT, 5 * n, 2.2) for n in range(288)),
    ]

    refusals = setpoint_table(observations, day).refusals()

    assert refusals == [
        "heating_c misses 11.1% of the period's 288 moments",
        "venting_c has a value at 42% of hour 5's moments",
    ]


def _miniature(tmp_path: Path, rows: list[str]) -> Path:
    """A time-series archive shaped as AGC4's, its Reference compartment's
    file holding `rows` under the real file's columns, those it reads."""
    header = (
        "time,compartment/air_temperature,compartment/heating_temperature_setpoint,"
        "compartment/ventilation_temperature_setpoint,compartment/humidity_deficit_setpoint"
    )
    archive = tmp_path / "timeseries.zip"
    with zipfile.ZipFile(archive, "w") as opened:
        opened.writestr(
            "autonomous_greenhouse_challenge4_timeseries/timeseries/reference.csv",
            "\n".join([header, *rows]) + "\n",
        )
        opened.writestr("__MACOSX/autonomous_greenhouse_challenge4_timeseries/._x", "")
    return archive


def test_the_reference_file_is_read_through_the_adapter(tmp_path: Path) -> None:
    """The adapter writes no observation for an empty cell, so each is a
    gap: of 00:00 and 00:05, the ventilation setpoint has one, the humidity
    deficit none; a row the file lacks, 00:10, is a gap of every setpoint."""
    archive = _miniature(
        tmp_path,
        [
            "2024-10-20 00:00:00+02:00,17.0,18.0,20.0,",
            "2024-10-20 00:05:00+02:00,17.1,18.0,,",
        ],
    )

    observations = reference_observations(archive)
    table = setpoint_table(observations, Period(PERIOD_START, PERIOD_START + timedelta(minutes=15)))

    assert table.gaps == {"heating_c": 1, "venting_c": 2, "humidity_deficit_g_m3": 3}
    assert table.hours[0].medians == {
        "heating_c": 18.0,
        "venting_c": 20.0,
        "humidity_deficit_g_m3": None,
    }


def test_the_packaged_table_is_taken_over_the_stated_period() -> None:
    """The table the baseline reads names the period the README states,
    in local summer time, and the rule it was held to; it is the made
    command's, with the dataset's attribution."""
    packaged = json.loads(files("greenhouse_sim.baselines").joinpath(PACKAGED).read_text())

    assert packaged["period"] == {
        "start": "2024-10-20T00:00:00+02:00",
        "end": "2024-10-27T00:00:00+02:00",
        "step_s": 300.0,
        "moments": 2016,
    }
    assert (PERIOD_START, PERIOD_END) == (
        datetime(2024, 10, 20, tzinfo=LOCAL),
        datetime(2024, 10, 27, tzinfo=LOCAL),
    )
    assert packaged["rule"] == {
        "most_missing_share": setpoints.MOST_MISSING_SHARE,
        "least_hour_share": setpoints.LEAST_HOUR_SHARE,
    }
    assert packaged["source"]["licence"] == "CC BY 4.0"
    assert packaged["source"]["made_by"] == (
        "python -m research.baselines.agc4_reference_setpoints.setpoints"
    )


@pytest.mark.slow
def test_the_table_is_the_adapters_setpoints_over_its_period() -> None:
    """The grower's practice baseline's reference test: the packaged table
    is, number for number, what the adapter gives of the Reference
    compartment's file over the stated period, each hour's median and its
    gaps, the coverage counted. It reads the archive `greenhouse-data
    prepare wur agc4-2024 --profile dev` fetches, and is skipped without
    it: the data are fetched, never committed."""
    data = DataDirectory()
    if not (data.raw(load_manifest(CHALLENGE)) / CHALLENGE_ARCHIVE).is_file():
        pytest.skip("the AGC4 2024 time-series archive is not fetched")
    archive = archive_path(data, CHALLENGE, CHALLENGE_ARCHIVE)
    table = setpoint_table(reference_observations(archive), Period(PERIOD_START, PERIOD_END))

    made = setpoints.written(table, provenance(load_manifest(CHALLENGE), CHALLENGE_ARCHIVE))
    packaged = json.loads(files("greenhouse_sim.baselines").joinpath(PACKAGED).read_text())

    assert json.loads(json.dumps(made)) == packaged
    assert json.dumps(made, indent=2, ensure_ascii=False) + "\n" == (
        files("greenhouse_sim.baselines").joinpath(PACKAGED).read_text()
    )
