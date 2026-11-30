"""A grower's practice, as a proxy (P25.8, decision 0081): the conventional
controller's rules (`katzin_2021_controls`) driven by the setpoints the
Reference compartment of the 4th Autonomous Greenhouse Challenge (AGC4,
2024) was run at, by hour of the day.

Its setpoints are a table packaged beside it,
`agc4_reference_setpoints.json`, derived from the dataset (Maree et al.
2025, doi:10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1, CC BY 4.0,
Wageningen University & Research, via 4TU.ResearchData) through its
adapter by `research/baselines/agc4_reference_setpoints/`, which states its
period, 20 to 26 October 2024, and why: for each hour of the local day,
the median of the compartment's heating and ventilation temperature
setpoints and its humidity deficit setpoint over the period, with their
gaps counted. The table is read through `SetpointTable`, refused if its
coverage broke the rule it states.

At each decision, the hour of the run's day, its day counted from its
start as the run's clock gives it, picks the table's hour:

- **heating:** the heating line starts at the hour's heating setpoint,
  below which the grower's climate computer heats;
- **venting for heat:** its line starts at the hour's ventilation
  setpoint, above which it opens the windows, in place of GreenLight's
  heating setpoint plus 5 K;
- **venting for humidity:** the hour's humidity deficit setpoint, its
  target, in g/m³, becomes the relative humidity at which air at the
  temperature the house's sensors read holds that deficit, where the line
  starts (`humidity_at_deficit_pct`); the grower's climate computer vents
  and fogs about it, and this house has no fogging;
- **closing for the cold:** a kelvin below the hour's heating setpoint, as
  GreenLight's is below its own.

The bands, the rounding, the cadence and everything the conventional
controller departs from GreenLight in are the conventional controller's
(`ConventionalRules`, `ConventionalController`), its settings. It reads
the house's air alone: its hours replace GreenLight's day. It is a proxy,
a logged trace of a grower's setpoints, never a counterfactual of what
the grower would have done in this house. It draws nothing, so it takes no
seed.
"""

from functools import cache
from importlib.resources import files
from typing import Annotated, Final, Literal, Self

from greenhouse_protocol.contracts.policy import PolicyIdentity
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    JsonValue,
    NonNegativeFloat,
    NonNegativeInt,
    model_validator,
)

from greenhouse_sim.baselines.katzin_2021_controls import (
    ConventionalController,
    ConventionalRules,
    Setpoints,
)
from greenhouse_sim.climate.psychrometrics import saturation_pressure_pa
from greenhouse_sim.units import HOUR_S, HOURS_A_DAY, KELVIN, PERCENT

# The packaged table, beside this module.
TABLE_FILE: Final = "agc4_reference_setpoints.json"
# Water vapour's specific gas constant, in J kg⁻¹ K⁻¹: the vapour's
# density from its pressure and temperature, as an ideal gas.
WATER_VAPOUR_J_KG_K: Final = 461.5
GRAMS_PER_KILOGRAM: Final = 1000.0


class HourSetpoints(BaseModel):
    """An hour of the local day's setpoints, each the median over the
    table's period: heating and ventilation temperatures, in °C, and the
    target humidity deficit, in g/m³; and how many of the hour's moments
    each missed."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    hour: Annotated[int, Field(ge=0, lt=HOURS_A_DAY)]
    heating_c: float
    venting_c: float
    humidity_deficit_g_m3: NonNegativeFloat
    gaps: dict[str, NonNegativeInt]


class SetpointTable(BaseModel):
    """The setpoints by hour of the day, as their file holds them: their
    source and its attribution, the period they are taken over, its
    coverage against its rule, and its 24 hours. Refused when the coverage
    broke the rule, or when its hours are not each hour of the day once,
    in order."""

    model_config = ConfigDict(frozen=True, extra="forbid", allow_inf_nan=False)

    table_version: Literal[1]
    source: dict[str, str]
    period: dict[str, JsonValue]
    rule: dict[str, float]
    coverage: dict[str, dict[str, float]]
    refusals: tuple[str, ...]
    hours: tuple[HourSetpoints, ...]

    @model_validator(mode="after")
    def _a_whole_day_within_its_rule(self) -> Self:
        if self.refusals:
            raise ValueError(f"the setpoints broke their coverage rule: {list(self.refusals)}")
        if [hour.hour for hour in self.hours] != list(range(HOURS_A_DAY)):
            raise ValueError("the table's hours are each hour of the day, once, in order")
        return self


@cache
def packaged_table() -> SetpointTable:
    """The packaged table of AGC4's Reference compartment's setpoints."""
    package = __name__.rpartition(".")[0]
    text = files(package).joinpath(TABLE_FILE).read_text(encoding="utf-8")
    return SetpointTable.model_validate_json(text)


def humidity_at_deficit_pct(deficit_g_m3: float, air_c: float) -> float:
    """The relative humidity, in %, of air at `air_c` °C that lacks
    `deficit_g_m3` grams of water a cubic metre of saturation: 100 times
    one less the deficit's share of the water saturated air holds, by the
    simulator's saturation pressure (Buck 1996) and the vapour as an ideal
    gas. Below 0 where the deficit is more than the air could hold."""
    saturated_g_m3 = (
        float(saturation_pressure_pa(air_c))
        / (WATER_VAPOUR_J_KG_K * (air_c + KELVIN))
        * GRAMS_PER_KILOGRAM
    )
    return PERCENT * (1 - deficit_g_m3 / saturated_g_m3)


class Agc4ReferenceSetpoints(ConventionalController):
    """The proxy, its devices and sensors from its context: see the module.
    Its settings are the rules' (`ConventionalRules`). Refused with settings
    those refuse, with a seed, and, as an episode starts, with no sensor of
    the house's air temperature or relative humidity."""

    identity: Final = PolicyIdentity(name="agc4_reference_setpoints", version="1")

    def __init__(self, settings: dict[str, JsonValue], seed: int | None) -> None:
        if seed is not None:
            raise ValueError("the proxy draws nothing: it takes no seed")
        self.rules = ConventionalRules.model_validate(settings)
        self._hours = packaged_table().hours

    def _setpoints(self, time_of_day_s: float, air_c: float) -> Setpoints:
        """The table's hour of the run's day: see the module."""
        hour = self._hours[int(time_of_day_s // HOUR_S)]
        return Setpoints(
            heating_c=hour.heating_c,
            venting_c=hour.venting_c,
            humidity_pct=humidity_at_deficit_pct(hour.humidity_deficit_g_m3, air_c),
        )
