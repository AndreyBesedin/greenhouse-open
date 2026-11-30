# GreenLight's controls for Katzin (2021), on a made-up day

The conventional controller, `katzin_2021_controls`
(`greenhouse_sim/greenhouse_sim/baselines/katzin_2021_controls.py`, P25.6,
decision
[0081](../../../docs/decisions/0081-a-benchmarks-measures-are-versioned-definitions-frozen-before-its-baselines-and-a-baseline-carries-its-provenance.md)),
writes GreenLight's rule-based climate controls for Katzin (2021,
[doi:10.18174/544434](https://doi.org/10.18174/544434), chapter 4), their
heating and ventilation lines, from their definitions. Its lines are held
to GreenLight's own, evaluated here on the same inputs.

## What is evaluated

- **The reference:** [GreenLight](https://github.com/davkat1/GreenLight)
  2.0.7 (commit d6282a1), BSD 3-Clause Clear, its wheel from PyPI checked
  by its sha256, `67b24ac7138cea3cc91cbba801ba1a33114ff006921f28add4313817870eaf9e`,
  set up by the crop reproduction's
  [`setup.sh`](../../reproductions/vanthoor_katzin/reference/setup.sh) in an
  environment of its own. Nothing in the repository imports it.
- **The model:** [`reference/control_reference.py`](reference/control_reference.py)
  loads, with GreenLight's own loader, the files its
  `main_vanthoor_2011.json` composes, less the crop and the weather: the
  greenhouse of Vanthoor (2011, chapter 8),
  `models/katzin_2021/definition/vanthoor_2011/greenhouse_vanthoor_2011_chapter_8.json`,
  then the controls, `controls_katzin_2021.json` in the same folder, both
  read from the installed wheel, their sha256 written with the output; then
  a CSV of the script's own inputs. That CSV names the air's temperature and
  vapour pressure (`tAir`, `vpAir`), which GreenLight's loader then takes
  as inputs in place of its states, with the day switch (`isDay`), the
  outside temperature (`tOut`) and the sun (`iGlob`). Every variable is
  worked out by GreenLight's own evaluation (`_compute_full_solution`, a
  private function of the pinned version), at each input's moment. No ODE
  is solved; no line of the heater or the vents reads the other states.
- **The made-up day:** 288 moments, every 5 minutes. The air rises through
  the night's closure of the vents for the cold and its heating band; holds
  at 19 °C while the day comes on over an hour, as GreenLight's hourly
  `isDay` does once interpolated; falls through the day's heating band and
  closure; rises through the day's venting band; and, the day gone off at
  once at 19 h, falls through the night's venting band. Its relative
  humidity runs from saturated to 60 % and back to 99 %, through 87 %, so
  that each of the vents' three lines is in turn the one that sets them.
- **The output:** [`reference/control_reference.json`](reference/control_reference.json),
  114 KB: GreenLight's version, the wheel's and the two definition files'
  sha256, the controls' parameters as GreenLight read them, each with its
  unit and the page of Katzin (2021) GreenLight cites for it, and a row per
  moment: the inputs, then the lines matched (`rhIn`, `heatSetPoint`,
  `uBoil`, `heatMax`, `ventHeat`, `ventRh`, `ventCold`, `uRoof`) and two not
  matched (`uThScr`, the thermal screen, which the house has none of;
  `uSide`, the side vents, none). Every number is written in full.
- **What it is held to:** `greenhouse_sim/tests/test_conventional_controller.py`,
  each line given the row's `tAir`, `rhIn` and `isDay`, within 1e-12
  absolute; the parameters, those of the controller's provenance file; the
  files' sha256, those above.

## Running it again

    research/reproductions/vanthoor_katzin/reference/setup.sh <folder>
    <folder>/venv/bin/python -I research/baselines/katzin_2021_controls/reference/control_reference.py \
        research/baselines/katzin_2021_controls/reference

It writes `reference/control_reference.json`, byte for byte the same, in
about a second; the file is committed as it is written (decision
[0063](../../../docs/decisions/0063-a-data-file-is-generated-committed-or-fetched-by-one-rule.md),
rule 3: a reference implementation's output).

## Licence

GreenLight is BSD 3-Clause Clear (its definitions folder's `readme.txt`,
`SPDX-License-Identifier: BSD-3-Clause-Clear`). The expected values are its
output and the parameters' values it read, with their units and its page
references, not its code or its definitions' text (decision
[0060](../../../docs/decisions/0060-two-published-tomato-models-become-crop-models-of-the-run.md)).
The script is the repository's own. The page references are GreenLight's,
as its controls file cites the thesis; they were not checked against the
thesis here.
