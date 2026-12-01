"""The baselines a benchmark compares policies with (P25.5, decision 0081).

Each is a policy like any other: the protocol's `Policy`, made by its
factory from its settings and its seed (`greenhouse_sim.experiment`'s
`PolicyEntry`), reading only its port. It names its devices and sensors
from its context, never by hand, and the dependency test holds this
package to what the port's own modules may import
(`tests/test_dependencies.py`).

Each carries its provenance beside its code, `<name>.provenance.json`,
read through the protocol's `BaselineProvenance`
(`greenhouse_protocol.baseline`): its source, its fidelity, what it could
see, its parameters, what it reads and gives, and its reference test.

- `nothing_on`: every device kept as it is.
- `naive_heating`: example 03's rule, the heater on below one temperature
  and off above another, by one sensor.
- `thermostat_and_vents`: heating and venting by day and by night with
  hysteresis and a dead band between them, and drying above a humidity
  limit, after the climate controller's loops.
- `katzin_2021_controls`: the conventional controller, GreenLight's
  rule-based controls for Katzin (2021), their heating and ventilation
  lines with their smoothed proportional bands, adapted to the house's
  sensors and equipment (P25.6).
- `agc4_reference_setpoints`: a grower's practice, as a proxy: the
  conventional controller's rules driven by the setpoints AGC4's Reference
  compartment was run at, by hour of the day, from a table derived from
  the dataset and packaged beside it (P25.8).
- `controller_loops`: a privileged reference, not a baseline to rank: a
  policy that keeps everything, run on a benchmark's reference scenario,
  so that the house's own controller's loops, reading its true air, run
  it (P25.7).
- `economic_nmpc`: the published economic controller, Panagopoulos et al.
  (2025), an oracle given the weather to come: a rule layer's lines chosen
  every 15 minutes over 6 hours to minimise the benchmark's priced score as
  a model of the house predicts it. Its solver is the optional extra
  `greenhouse-sim[nmpc]` (`economic_nmpc_problem`), and its house model a
  file its settings name.

What they read of the house, and the devices they may set, they find
through `house`.
"""

from functools import cache
from importlib.resources import files
from typing import Final

from greenhouse_protocol.baseline import BaselineProvenance

# A baseline's provenance file, beside its module: `<name>.provenance.json`.
PROVENANCE_SUFFIX: Final = ".provenance.json"


@cache
def packaged_provenances() -> tuple[BaselineProvenance, ...]:
    """Every baseline's provenance packaged here, by name; each file is
    named for the baseline it describes, and refused otherwise."""
    found = []
    for path in files(__name__).iterdir():
        if not path.name.endswith(PROVENANCE_SUFFIX):
            continue
        provenance = BaselineProvenance.model_validate_json(path.read_text(encoding="utf-8"))
        if path.name != f"{provenance.name}{PROVENANCE_SUFFIX}":
            raise ValueError(f"{path.name} is the provenance of {provenance.name!r}")
        found.append(provenance)
    return tuple(sorted(found, key=lambda provenance: provenance.name))


def provenance(name: str) -> BaselineProvenance:
    """A packaged baseline's provenance, by its name."""
    for packaged in packaged_provenances():
        if packaged.name == name:
            return packaged
    raise KeyError(f"no baseline {name!r} is packaged")
