"""The forecasters an episode's information budget names (decision 0061),
built for its run: persistence, from the observations its port delivers,
and the weather to come, an oracle's (P25.9).

The weather to come (`WeatherTruth`, provider `weather-truth`, version 1)
is the run's own weather, as it will be: what no one could know when it is
issued, so its basis is privileged and a budget that names it is an
oracle's, reported apart from the matched policies' and never ranked with
them (decisions 0061 and 0081). It is issued at the run's start and every
15 minutes after, each issue forecasting the next 6 hours in steps of 15
minutes, each step's value the weather's at the step's middle: the outside
air's temperature and relative humidity, the global radiation, the wind's
speed and direction, and the barometric pressure. It states no
uncertainty.

It reads the simulated world's weather, so it is no module of a policy's
port (`tests/test_dependencies.py`): the runner builds it, and the port
serves it as any forecaster, as the budget names it.
"""

from collections.abc import Callable, Mapping, Sequence
from datetime import datetime, timedelta
from typing import Final

from greenhouse_protocol.budget import (
    ForecastProvider,
    ForecastUncertainty,
    InformationBasis,
    InformationBudget,
)
from greenhouse_protocol.enums import ObservationType
from greenhouse_protocol.forecast import Forecast
from greenhouse_protocol.observation import Observation

from greenhouse_sim.services.forecasts import PERSISTENCE, Forecaster
from greenhouse_sim.weather.state import WeatherState

WEATHER_TRUTH_ID: Final = "weather-truth"
WEATHER_TRUTH_VERSION: Final = "1"
# How often it issues, and how far ahead, in steps of how long, in seconds.
ISSUED_EVERY_S: Final = 900.0
HORIZON_S: Final = 21600.0
STEP_S: Final = 900.0
# Each quantity it forecasts, and the weather's field that gives it.
FORECAST: Final[Mapping[ObservationType, str]] = {
    ObservationType.OUTSIDE_AIR_TEMPERATURE_C: "air_temperature_c",
    ObservationType.OUTSIDE_RELATIVE_HUMIDITY_PCT: "relative_humidity_pct",
    ObservationType.OUTSIDE_GLOBAL_RADIATION_W_M2: "global_radiation_w_m2",
    ObservationType.OUTSIDE_WIND_SPEED_M_S: "wind_speed_m_s",
    ObservationType.OUTSIDE_WIND_DIRECTION_DEG: "wind_direction_deg",
    ObservationType.OUTSIDE_BAROMETRIC_PRESSURE_HPA: "barometric_pressure_hpa",
}


class WeatherTruth:
    """The run's weather to come, as it will be: see the module."""

    provider = ForecastProvider(
        provider_id=WEATHER_TRUTH_ID,
        version=WEATHER_TRUTH_VERSION,
        basis=InformationBasis.PRIVILEGED,
        quantities=frozenset(FORECAST),
        issued_every_s=ISSUED_EVERY_S,
        horizon_s=HORIZON_S,
        uncertainty=ForecastUncertainty.NONE,
    )

    def __init__(self, weather_at: Callable[[float], WeatherState], end_s: float) -> None:
        # The run's weather on its clock, and the run's end, past which no
        # weather is forecast.
        self._weather_at = weather_at
        self._end_s = end_s

    def issue_due(
        self,
        observed: Sequence[Observation],
        *,
        start: datetime,
        greenhouse_id: str,
        after: datetime | None,
        until: datetime,
    ) -> list[Forecast]:
        """The issues after `after`, the first at the run's start if none,
        through `until`; `observed` is not read."""
        every = timedelta(seconds=ISSUED_EVERY_S)
        first = 0 if after is None else (after - start) // every + 1
        last = (until - start) // every
        forecasts: list[Forecast] = []
        for issue in range(first, last + 1):
            forecasts += self._issued(start, greenhouse_id, issue)
        return forecasts

    def _issued(self, start: datetime, greenhouse_id: str, issue: int) -> list[Forecast]:
        issued_s = issue * ISSUED_EVERY_S
        issued_at = start + timedelta(seconds=issued_s)
        forecasts = []
        for step in range(round(HORIZON_S / STEP_S)):
            from_s = issued_s + step * STEP_S
            if from_s + STEP_S > self._end_s:
                break
            weather = self._weather_at(from_s + STEP_S / 2)
            for quantity, field in FORECAST.items():
                value = getattr(weather, field)
                if value is None:
                    continue
                forecasts.append(
                    Forecast(
                        forecast_id=f"{WEATHER_TRUTH_ID}-{quantity}-i{issue}-s{step}",
                        greenhouse_id=greenhouse_id,
                        provider_id=WEATHER_TRUTH_ID,
                        provider_version=WEATHER_TRUTH_VERSION,
                        issued_at=issued_at,
                        valid_from=start + timedelta(seconds=from_s),
                        valid_until=start + timedelta(seconds=from_s + STEP_S),
                        quantity=quantity,
                        value=float(value),
                    )
                )
        return forecasts


def forecasters_for(
    budget: InformationBudget, weather_at: Callable[[float], WeatherState], end_s: float
) -> tuple[Forecaster, ...]:
    """The forecasters that serve `budget`'s providers, each the simulator
    has: persistence, and the weather to come, of the run's weather
    `weather_at` through `end_s`. A provider it has none of is left for the
    port to refuse, naming it."""
    serving: list[Forecaster] = []
    for wanted in budget.forecasts:
        if wanted.provider_id == PERSISTENCE.provider.provider_id:
            serving.append(PERSISTENCE)
        elif wanted.provider_id == WEATHER_TRUTH_ID:
            serving.append(WeatherTruth(weather_at, end_s))
    return tuple(serving)
