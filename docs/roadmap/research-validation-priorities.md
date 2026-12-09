# Research validation and experiment priorities (proposal)

**Status:** Proposed, 2026-10-27, with
[decision 0057](../decisions/0057-a-published-model-is-reproduced-and-validated-before-the-crops-grow.md).
It orders the work after the projects in progress; it changes no numbered
project's scope. Its [next experiments](#next-experiments-and-their-gates),
after the first benchmark's result, were added on 2026-12-04. The projects'
own documents ([P11](archive/p11-climate-setpoints.md),
[P12](archive/p12-setup-builder.md), [P13](archive/p13-actions.md),
[P14](archive/p14-models-by-manifest.md)) and the roadmap's [future
work](future-work.md) hold the plans it orders.

## Why now

The simulator has deterministic runs, the protocol's records for what a
greenhouse observes and what is done to it, a setup builder, adapters for
recorded datasets, two tomato models of its own, and a registry of models
under way (P14). Its runs are reproducible, and its models can be swapped.
Neither shows that a model is right. The next milestone is a result that
others can check: a published model reproduced, then held to measured
data.

## Priority order

1. **Close the audit.** The [repository audit](../audits/2026-10-13-repository-audit.md)'s
   table maps each of its 30 findings to the work that answered it;
   `AUDIT.1` to `AUDIT.4` close with P14. Nothing else is planned for it.
   A finding found open again is fixed as any defect is, and the second
   audit, on the roadmap, is the next look.
2. **Finish the setup builder as far as P12.3.** P12.0 to P12.3 are done.
   What is left of them is [P12](archive/p12-setup-builder.md)'s QA scenario, run
   in the browser and recorded, and its open questions, answered or
   carried into P20 and P21. Nothing more is added to the viewer for
   now, and no assistant.
3. **Finish what a first experiment needs of P14, P11 and P13.** Of
   [P14](archive/p14-models-by-manifest.md), each model registered with its
   identity, version, parameters, checkpoint state and conformance tests,
   and chosen by the manifest. Of [P13](archive/p13-actions.md), P13.9's policy loop
   on the run, the first user of item 7; P13 is done, its QA recorded.
   Of [P11](archive/p11-climate-setpoints.md), P11.2, venting and humidity
   on the controller, for a rule-based climate baseline and a matched
   Modelica comparison; the rest waits. The gateway's speed, which bounds a
   plan at 1,000 occurrences, waits for an experiment that needs larger
   plans.
4. **Reproduce two published tomato models, then make them crop models of
   the run.** Reduced-State TOMGRO, five daily states, a compact and fast
   model, and Vanthoor's model as Katzin simplified it, a richer one with
   sub-daily dynamics, answer different questions: both are planned, and
   neither waits on the other's success (decision
   [0060](../decisions/0060-two-published-tomato-models-become-crop-models-of-the-run.md),
   after [the tomato model memo](../research/tomato-model-feasibility.md)).
   Each goes through three milestones, each its own claim:
   - **(A) Reproduced on its own,** outside the packages, from the
     publications, and compared on the same inputs with a pinned reference
     implementation, named for what it is: GreenLight, the Katzin group's,
     for Vanthoor's model; Oliveira et al.'s, a later implementation, not
     the 1999 authors', for Reduced-State TOMGRO. Agreement shows the
     implementation, not the model.
   - **(B) A crop model of the run,** registered with its parameters, each
     with its source, and its version (decisions 0054 and 0055), chosen by
     the manifest, integrated as decision
     [0062](../decisions/0062-a-crop-model-declares-its-scope-drivers-outputs-and-capabilities.md)
     has it (a declared scope and reference area, a named driver profile,
     declared capabilities), checkpointed and replayed, held to a
     conformance test, and shown in a documented scenario; its outputs are
     predictions until (C).
   - **(C) Validated on measured crop data** (item 5).
   The organ and simple models stay, as baselines. Done: Reduced-State
   TOMGRO's milestone A,
   [`research/reproductions/reduced_tomgro`](../../research/reproductions/reduced_tomgro/README.md),
   which agrees with Oliveira et al.'s implementation on every state and
   day of a synthetic season; and Vanthoor's model's,
   [`research/reproductions/vanthoor_katzin`](../../research/reproductions/vanthoor_katzin/README.md),
   whose rates agree with GreenLight's at the same states, and whose run
   agrees with GreenLight's, both converged, on every output and hour of
   the same season. At GreenLight's default solver settings, the run
   reproduces neither GreenLight's answer nor GreenLight's own answer to
   the declared tolerances.
   Of milestone B, Reduced-State TOMGRO is a crop model of the run, grown
   in the TOMGRO house's documented season ([P14.10](archive/p14-models-by-manifest.md#steps)).
   Vanthoor's model is one too: registered as `vanthoor_katzin`, version
   1, with GreenLight 2.0.7's parameters and the `house_hours` driver
   profile, version 1, chosen by a manifest, checkpointed and replayed,
   and held to its conformance tests (`test_crop_models.py`,
   `test_area_crop.py`, `test_run_vanthoor.py`); its rung
   (`core.vanthoor_crop.VanthoorRung`) is held to its reproduction on
   every state and hour (`test_vanthoor.py`); and it is grown in the
   Vanthoor house's documented season
   ([the two tomato models in the run](../research/tomato-models-in-the-run.md)),
   its outputs predictions. For both models, the first driver profile's
   effect is measured against the reproduction's forcing and with a
   canopy's temperature, simulated by GreenLight's greenhouse, as decision
   0062 asks
   ([`research/integrations/driver_profiles`](../../research/integrations/driver_profiles/README.md)).
   Milestone B is done for both. Milestone C is item 5's test on AGC4,
   run once: neither model beats its baseline there, and a claim of
   their outputs is bounded by that report.
5. **Validate on measured data, as a workflow others can repeat.** Begin
   with the WUR AGC4 dataset, through its adapter, where what it measures
   and its licence allow: inventory what it records (weather, climate,
   CO₂, light, equipment, crop and yield measurements), its sampling and
   what is missing ([the AGC4 memo](../research/agc4-coverage.md)), and
   assess Oliveira et al.'s greenhouse tomato observations the same way,
   their licence (non-commercial) included. Fix the calibration and test
   data before any tuning, by held-out compartments or periods. Report the
   metrics, sample counts, missing data and run times, and compare crop or
   climate outputs only where their definitions and units match.
   Done: the AGC4 inventory, checked against the publisher's own files,
   and its two time-series archives profiled
   ([`research/validation/agc4`](../../research/validation/agc4/README.md)):
   rows, spans and gaps per channel, and the fruit weighed and dried; and
   each model's drivers and outputs mapped to its columns and measurements
   ([the mapping memo](../research/agc4-model-mapping.md)); and the hourly
   drivers of each 2024 compartment and 2023 light zone built, and the
   harness that runs either model on them, as decision 0076 fixes them;
   and each model calibrated on the 2023 pre-trial, as its manifest names
   it, with its fit on the calibration data; and the test on 2024's
   fruit written, its baseline, conversions and sensitivities with it,
   and run once
   ([the result](../../research/validation/agc4/README.md#the-result)):
   both models predict too little fruit, by 47 and 51 % on average, and
   neither beats the baseline, the pre-trial's crop at the same age.
   Each calibration is also a crop parameter set, P20's format, cited by
   its name, version and digest
   ([the sets](../../research/validation/agc4/README.md#the-calibration)).
   Oliveira et al.'s observations are assessed
   ([the memo](../research/oliveira-observations.md)): usable for
   non-commercial research, with anything derived marked and kept out of
   the packages, or on their authors' terms; whether to validate on them
   is a decision of its own.
6. **Compare with Modelica, bounded.** As the roadmap's greenhouse R&D
   workflows and Modelica comparison plan it: one documented, measured
   interval of TiGwerLib reproduced in OpenModelica, then compared on
   matched inputs, its blockers recorded rather than worked around.
   OpenModelica is set up for it
   ([research/modelica](../../research/modelica/README.md)): its release
   1.25.0 in its container, with TiGwerLib 0.7.0 and the libraries it
   uses, each pinned. TiGwerLib's global model builds and simulates a day
   with DASSL; CVODE, the solver its experiment names, stops in the first
   second. The indoor climate of the paper it was published with,
   Sourisseau et al. (2026), is reproduced for its Fig 8 and Fig 9 windows,
   within tolerances stated before the runs at every moment compared; July
   misses one moment OpenModelica wrote off its grid. The simulator's
   indoor air temperature is compared with that reproduction on matched
   inputs, as stated before its runs
   ([the comparison](../../research/modelica/README.md#comparing-the-simulator-with-tigwerlib)):
   its whole house, built from TiGwerLib's geometry and roof windows,
   under TiGwerLib's recorded weather, its windows opened as TiGwerLib's
   records open them and its heater giving the heat TiGwerLib's pipes
   give, its own parameters its defaults. It agrees with TiGwerLib on no
   day of either window by the paper's bar, a day's RMSE of 1.6 K: it
   runs 4.2 K colder on average in January, most at night, and 2.3 K
   warmer in July, by day, while July's nights agree to an RMSE of
   0.66 K. The relative humidity is not compared, and five of
   TiGwerLib's processes are recorded as blockers, not worked around:
   its screens, its crop's exchanges with the air, the heat its floor,
   soil, structure and crop store, its roof's radiation to the sky, and
   walls on corridors rather than outside. The differences go the way
   those blockers would push them. Taking each out of TiGwerLib in turn
   ([the apportioning](../../research/modelica/README.md#apportioning-the-gap-among-the-blockers))
   finds that in January the screens account for the most, then the heat
   stored, the corridors and the deep soil, while the cold sky hides part
   of the gap; and that in July the crop's transpiration accounts for the
   day's warmth, all six out bringing July's RMSE to 1.89 K, while in
   January it hides part of the gap, as the sky does. Making
   the blockers the simulator's own components, each held to
   its reference and the comparison run again after it, is
   [P24](p24-house-components-and-a-multi-node-climate.md).
7. **Benchmark greenhouse decisions, repeatably.** Not only an interface
   and a rule: a capability to compare decisions fairly (decision
   [0061](../decisions/0061-greenhouse-decisions-are-benchmarked-through-interfaces-built-for-it.md),
   after [the policy evaluation memo](../research/policy-evaluation-contract.md)).
   A policy reads observations and the run's clock, never the truth, and
   acts through the protocol's plans; the evaluation alone reads the
   truth. In stages:
   1. the contracts: observations, actions, capabilities, identity and
      security, and the clock, for policies in the process and remote
      ([P15](archive/p15-policy-port.md));
   2. an experiment harness: the policy's identity, its actions' trace,
      paired seeds and weather ([P23](archive/p23-experiments.md), done);
   3. the measures, defined exactly, with the evaluator's instrumentation
      and the constraints' handling
      ([P25](p25-measures-and-baselines.md), P25.1 to P25.4, done);
   4. a portfolio of baselines, from the literature and from growers'
      practice and simple rules, each with its provenance
      ([P25](p25-measures-and-baselines.md), P25.5 to P25.8, done);
   5. comparisons with policies of increasing complexity, started in
      [P25](p25-measures-and-baselines.md) with one published controller
      (P25.9, and the first result, P25.11, done); the rest in the
      [next experiments](#next-experiments-and-their-gates) and the
      [future work](future-work.md#intelligence-components).
   Climate-only experiments can run early; claims on yield or economics
   wait for the crop models of item 4. Forecasts and perception stay with
   the intelligence components, on the same foundation.
8. **[P20](p20-crop-parameter-assets.md), crop parameters as versioned assets,** once the registry and
   the first published model carry versioned parameters. A calibration
   never changes a model's published defaults.

It is an order of priority, not a chain: a model survey or a dataset's
inventory goes on beside items 1 to 3, and no audit or viewer work holds
up the first reproduction.

**Later, as the roadmap records them:** cucumber, strawberry and sweet
pepper, after the tomato's reproduction has tested the registry's crop
interface; [P21](p21-rows-of-different-crops.md)'s rows of different crops; crop
work within the day; the CO₂ and light targets; the checks' time; the
second audit; and the assistant in the viewer, after it.

## Next experiments and their gates

The first benchmark,
[climate-spring version 1](../../research/benchmarks/climate_spring_v1/README.md),
is done. Its measures were frozen before its baselines ran, and it has five
matched policies, a privileged and an oracle reference, and four tuning and
ten held-out conditions. It has a report on each set of conditions: 28
episodes and 70. [`figures.py`](../../research/benchmarks/figures.py) draws
its figures from a report and its records. Its records were then run again
([its records, run again](../../research/benchmarks/climate_spring_v1/README.md#its-records-run-again)).
From v0.9.0, each of the matched policies' 50 held-out records and the
privileged reference's 10 replays to its digest; none of the economic
controller's 10 does. Its experiment run again whole from 7f89f80c gave 7
of its 10 records digest for digest. On the other three, a level on the
other side of a rounding (condition 0) and decisions skipped past their
10 s (conditions 2 and 5) moved its scores in the third or fourth figure
at most. Its priced score, its K·h outside the night band and its mean
heat are the report's.

The items below order the work after it, and change no project's scope: a
project or a step is numbered in its own document when its first pull
request lands. Each experiment is frozen before it runs, as climate-spring
v1 was, in a statement merged first. The statement names its conditions,
comparator, measures, budgets, number of episodes and handling of failures.

### First: the climate benchmark, repeatable and closed

1. **The economic controller, repeatable.** Its decisions rest on IPOPT,
   through CasADi. Its linear algebra runs on CasADi's own OpenBLAS where
   CasADi ships one, and by default on a thread for each core. Two sources
   of variation are told apart, and each is measured:
   - **the solver's,** on fixed inputs: whether the same problems, solved in
     several processes at once on an idle and on a loaded machine, give the
     same solutions bit for bit, with the linear algebra on one thread and
     on its default threads;
   - **the budget's:** how many decisions pass their 10 s, alone and with
     other work beside them.

   A fix is held to records that replay to their digests, never to a looser
   comparison. The budget and its skips stay as the benchmark states them,
   and v1's records and report stay as they are. If exact replay cannot be
   had, a decision says how numerical repeatability is reported beside it,
   with a tolerance stated before it is measured.
2. **P25 closed:** its example and guide (P25.12) and its QA scenario
   (P25.13), as [its document](p25-measures-and-baselines.md) states them.
3. **Sensor robustness:** how a systematic error in the readings moves the
   matched policies' heat and their air's time outside its bands.
   - **Its own benchmark.** It is versioned apart from v1, on conditions
     drawn for it, since v1's held-out conditions are published. A run on
     v1's conditions is exploratory, and is labelled so.
   - **One factor.** The sensors' imperfections are already the
     simulator's (`greenhouse_sim.world.sensors`: bias, drift, noise,
     quantization, dropout, latency). The first experiment moves the bias of the house's air
     temperature sensors from the benchmark's nominal value, at offsets
     fixed before it runs. The least is 0 and ±0.5 K, with ±0.25 and ±1 K
     added only if the pilot's time allows.
   - **Readings only.** An open-loop test shows that an offset changes the
     readings and nothing else: the house's air, the timestamps and every
     other random stream are as they are without it.
   - **Matched.** The thermostat (P2), the conventional controller (P3) and
     the grower's proxy (P4) run with the same readings, permissions,
     cadence and budget. A reference may run beside them, labelled and
     never ranked.
   - **Paired.** Each policy at each offset is compared with itself at
     0 K, condition by condition, with the interval bootstrapped over
     conditions. The measures are heat given, K·h and hours outside each
     band, humidity, feasibility, decisions skipped and readings missed.
   - **Sized by a pilot.** One of its tuning conditions gives the time and
     the disk an episode takes. Three policies at three offsets on ten
     conditions are 90 episodes.
   - **Then noise and gaps.** Seeded noise, and missing readings both
     contiguous and scattered, come once the offsets are reported. Missing,
     stale and filled-in readings are told apart.

   The economic controller reads its sensors' mean, which reads about
   0.25 K warm at night
   ([the benchmark](../../research/benchmarks/climate_spring_v1/README.md)).
   That motivates the experiment. It does not show an effect.

   **The first experiment has run,** at offsets of 0 and ±0.5 K
   ([its statement and result](../../research/benchmarks/climate_spring_air_bias_v1/README.md#the-run)).
   Each policy that heats gave 5.6 % to 6.6 % less heat when its sensors
   read 0.5 K high, and about as much more when they read low. The
   conventional controller's air moved outside its bands the other way
   from the other policies', and its priced score ranked first of the
   matched policies at +0.5 K and third at −0.5 K. Its air, run again from
   its records, left its bands mostly by the top, and reading low it ran
   further over
   ([the split](../../research/benchmarks/climate_spring_air_bias_v1/README.md#p3s-air-run-again)).
   Which side the other policies' air leaves by is not yet measured.

### Next: policies and recorded observations

4. **A matched learning policy:** a small climate-control policy, from an
   existing reproducible and licensed implementation, assessed before it is
   trained at scale.
   - **Its contract.** Its readings, bounded actions, cadence and reward
     come from the benchmark's contract. No hidden truth, future weather
     or evaluator output is among its inputs. A privileged training signal,
     if one is used, is declared, and the training labelled for it.
   - **Measured first.** Rollouts' throughput and memory are measured
     before training is sized. It goes through the policy port and the
     runner, with no second simulator.
   - **Frozen.** Its training, validation and test conditions are versioned,
     and so are its normalisation, reward, budget, algorithm and evaluation
     seeds. It is never tuned on test scores, v1's or its own.
   - **Kept.** Training seeds, checkpoints' digests, environment versions,
     learning curves and runtime are recorded.
   - **Compared** with the conventional baselines on the same conditions.
     Its training seeds are averaged within each condition before paired
     inference. A negative result is a result.

   [Its statement](../../research/benchmarks/climate_spring_learning_v1/README.md)
   is merged before it trains: what it reads and sets, its training
   through the runner, how its networks are picked, and its held-out run
   beside the matched policies.

   **It has run,** on the sensor-offset experiment's held-out conditions
   ([its result](../../research/benchmarks/climate_spring_learning_v1/README.md#the-held-out-run)).
   Its priced score was the lowest of the matched policies' at every
   offset, 0.31 EUR m⁻² (0.23 to 0.39) below the conventional
   controller's at no offset, with less heat and its air less far
   outside each band; half a kelvin of offset moved it by 0.03 at most. It was trained
   for that score, and how it decides is not yet measured.
5. **A matched predictive controller:** a forecast with declared errors and
   provenance, under the matched policies' information budget, or
   persistence alone, against equally informed policies, on a new
   benchmark. The economic controller, with the weather to come, stays a
   reference outside the rankings.
6. **Recorded-data replay:** AGC4's adapters
   (`greenhouse_adapters.wur`) give a chronological trace of a
   compartment's timestamped readings, with its gaps and its capabilities.
   - **Checked:** a test shows that no reading comes before its time, and
     that the delivered record replays to its digest.
   - **Reported:** the coverage, and the actions it cannot take.
   - **Never counterfactual:** an action is never scored against the
     outcome actually recorded. A counterfactual response needs a simulator
     validated for it.
7. **Other policies, and decisions a person supervises,** once matched
   evaluation is established. They use the same observations and actions,
   and their records hold the information they had, interventions, latency
   and budget. Optional dependencies stay outside the core packages.
   Assisted decisions are told apart from autonomous ones. No assistant
   in the viewer is implied.

### Beside them: the models' fidelity

8. **Climate:** [P24](p24-house-components-and-a-multi-node-climate.md), in
   its own order, its components chosen by the winter and summer
   [ablations](../../research/modelica/README.md).
   - **Held to:** physical invariants, units and its source.
   - **After each component:** the matched reference comparison runs again,
     and reports both seasons, by day and by night, regressions included.
   - **Validated:** on measured conditions it was not fitted on.
   - **New version:** a new climate model makes a new benchmark version.
     It never replaces v1's results.
9. **Crop:** an audit of the AGC4 calibration's planting density, cultivar,
   dry-to-fresh conversion and targets, against the calibration data and
   their sources.
   - **Frozen first:** any new calibration and test protocol, and an
     independent, licensed test dataset found, before tuning again. AGC4's
     2024 challenge was the test of
     [decision 0076](../decisions/0076-the-tomato-models-are-calibrated-on-agc4s-pre-trial-and-tested-once-on-its-challenge.md),
     and is no longer unseen.
   - **Versioned:** the parameter sets, with errors reported against a
     fixed baseline.
   - **No ranking:** yield or profit are not ranked before the model is
     validated for them.

### What each new result holds

- **Named:** its scenario, measures, information budgets, conditions, code
  revision, settings and digests, its commands, and its known limits.
- **Kept:** earlier manifests and reports stay as they are. A change to an
  experiment's contract makes a new version.
- **Run small first:** a headless end-to-end case runs before the full
  held-out run, and its tests and failures are recorded.
- **Reused:** the report and the figures come from the existing evaluator
  and `figures.py`. A guide is added only where it helps another
  contributor reproduce the result.
- **Data:** its data files follow
  [decision 0063](../decisions/0063-a-data-file-is-generated-committed-or-fetched-by-one-rule.md),
  with their licences.
- **Bounded:** a climate-only experiment does not wait on the crop models,
  and no synthetic outcome is claimed as a measured greenhouse benefit.

## A reproducible result

A reproduction or a validation says which it is, and has:

- the publication, its authors and DOI, and the dataset's identifier and
  version;
- each parameter's value, unit and source, and each reused artefact's
  licence, with nothing redistributed that its licence does not allow;
- its inputs, their units, time steps and alignment;
- a recipe that runs it, with the model's version and the commit;
- its calibration and test data told apart;
- its metrics, its known differences, and the processes it leaves out.

A deterministic test that passes is not a validation, and a synthetic
signal is not a measurement.

## First deliverables

- A survey of tomato models, and the two chosen, in a decision (0060), with
  how a crop model declares its scope, drivers, outputs and capabilities
  (0062).
- Both models reproduced on their own, each compared with its pinned
  reference implementation, the differences explained (milestone A).
- Both made crop models of the run, chosen by the manifest (milestone B).
- An inventory of the AGC4 dataset, and an assessment of Oliveira et al.'s
  observations, for those models, with their calibration and test data
  fixed.
- TiGwerLib's documented interval reproduced in OpenModelica, or its
  blockers recorded.
- The benchmark decided (0061), then its contracts and harness, then its
  baselines.

## Not now

No assistant or other natural-language interface; no proprietary
modelling software required; no four crops at once; the organ model not
replaced; and no claim that the simulator does what Modelica does.

## To decide before the work starts

Each reproduction's tolerances, stated before its run (decision 0060);
which measured data constrain the models, AGC4's or Oliveira et al.'s; the
first splits and metrics; and which baselines and measures a first
benchmark uses.

Decision
[0076](../decisions/0076-the-tomato-models-are-calibrated-on-agc4s-pre-trial-and-tested-once-on-its-challenge.md),
accepted, makes the second and third for the tomato models: AGC4 first,
calibrated on its 2023 pre-trial and tested once on its 2024 challenge,
with its conversions, metrics and a baseline fixed before.
