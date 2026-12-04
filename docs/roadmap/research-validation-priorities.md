# Research validation and experiment priorities (proposal)

**Status:** Proposed, 2026-10-27, with
[decision 0057](../decisions/0057-a-published-model-is-reproduced-and-validated-before-the-crops-grow.md).
It orders the work after the projects in progress; it changes no numbered
project's scope. The projects' own documents ([P11](archive/p11-climate-setpoints.md),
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
      ([P25](p25-measures-and-baselines.md), P25.1 to P25.4 done);
   4. a portfolio of baselines, from the literature and from growers'
      practice and simple rules, each with its provenance
      ([P25](p25-measures-and-baselines.md), first portfolio done);
   5. comparisons with policies of increasing complexity, started in
      [P25](p25-measures-and-baselines.md) with one published controller
      (first held-out result done); the rest in the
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

## Next experiments and their gates (proposal)

The first [climate benchmark](../../research/benchmarks/climate_spring_v1/README.md)
has its frozen measures, five matched policies and two labelled references,
four tuning and ten held-out conditions. Its report covers 98 episodes.
The figures and record checks are now available. The 50 matched held-out
records and ten privileged-loop records replay to their digests from v0.9.0;
the ten economic NMPC records do not all do so. A second NMPC run from
7f89f80c reproduced seven digests and the reported aggregate heat, priced
score and night deviation to the report's precision. Solver rounding and
wall-clock budget skips remain distinct sources of variation.

The following orders the remaining work, without changing P24, P25 or P26's
scope. Numbered projects and steps are assigned when implementation starts.

### First: finish and strengthen climate evaluation

- **Close P25:** deliver P25.12's small scored example and recipes for
  measures and baselines, then P25.13's QA, including the distinction
  between exact record replay and numerical repeatability. Document a
  minimal end-to-end command sequence and keep the original reports intact.
- **Reproduction under compute budgets:** isolate solver repeatability
  (fixed input and solver/thread configuration) from runtime skips (isolated
  and contended workers). Measure decision differences, skipped decisions,
  trace digests and per-condition score differences. State any numerical
  tolerance before running. Record dependency versions, threads, hardware
  and load where relevant; do not remove timeouts, weaken digest checking or
  describe an approximate result as exact. If needed, propose a new decision
  for how numerical repeatability is reported beside exact replay.
- **Sensor robustness:** create a separately versioned climate-only
  benchmark, with unperturbed controls and paired perturbations on the same
  weather and initial conditions. Start with fixed temperature offsets
  (candidate levels 0, ±0.25, ±0.5 and ±1 K relative to the nominal sensor
  configuration); extend to seeded noise and missing readings, including
  contiguous gaps, only after the bias experiment works. Vary one factor at
  a time; freeze actual levels, seeds, missing-data semantics, scoring and
  failure handling before execution. Use the existing sensor and policy
  contracts, not a second simulator. Test that observations alone change
  in an open-loop run, with truth, timestamps and other random streams
  unchanged as intended. Compare the conventional controller, grower proxy
  and thermostat with identical information and budgets; keep oracle and
  privileged references separate. Report paired changes in delivered heat,
  day/night K·h, humidity, feasibility, missed readings and skips, with
  condition-level intervals. The NMPC offset hypothesis is a motivation,
  not a demonstrated causal effect. Use new untouched weather/seed
  conditions for confirmatory results; any use of v1's published conditions
  is explicitly exploratory.

### Next: policies and recorded observations

- **A matched learning baseline:** assess an existing reproducible,
  licensed RL implementation and a small climate-control policy first.
  Choose observations, bounded semantic actions, decision cadence and
  reward from the benchmark contract, with no hidden truth, future weather
  or evaluator data in policy inputs; if privileged training signals are
  used, declare them and label the training regime separately. Profile
  rollout throughput and memory before committing to training scale; reuse
  the policy port and runner. Freeze a versioned training/validation/test
  split, normalization, reward, budget, algorithm and evaluation seeds;
  reserve new test conditions, never tune on published or new test scores.
  Keep training seeds and checkpoint digests, environment versions, learning
  curves and runtime. Compare the frozen policy and conventional baselines
  on the same newly specified benchmark; aggregate policy seeds within
  weather condition before paired inference. A negative result is a result.
- **A matched predictive controller:** provide a forecast with declared
  errors and provenance under the same information budget, or compare
  persistence-only forecasting with equally informed policies in a new
  benchmark. Keep the existing perfect-weather reference out of rankings.
- **Recorded-data replay:** use an existing licensed AGC4 adapter to
  demonstrate timestamped observations, gaps and capabilities in a
  chronological trace. Test no future observations and deterministic replay
  of the delivered record. Report coverage and unavailable actions; never
  score a counterfactual action against the actual recorded outcome.
  Counterfactual responses need a separately validated simulator.
- **Other downstream policies and supervised decisions:** after matched
  evaluation is established, expose the same observation/action contract,
  recording information, interventions, latency and budget. Keep optional
  dependencies outside the core and distinguish assisted decisions from
  autonomous ones. No new assistant in the viewer is implied.

### In parallel: model fidelity

- **Climate:** continue [P24](p24-house-components-and-a-multi-node-climate.md)
  in its own order, using the winter/summer
  [ablations](../../research/modelica/README.md) to motivate components.
  Hold each to physical invariants, units and its source; rerun the matched
  reference comparison after each component and report both seasons and
  day/night errors, including regressions. Use independent measured
  conditions for validation. A new climate backend requires a new benchmark
  version, not a replacement of v1's results.
- **Crop:** audit transplant density, cultivar suitability, fruit
  dry-to-fresh conversion and target definitions using calibration data
  and source documentation. Freeze any new calibration/validation protocol
  and find an independent licensed test dataset before tuning again;
  AGC4 2024 is no longer an untouched holdout. Keep parameter assets
  versioned and report errors against a fixed baseline. Do not rank yield
  or profitability before the relevant model is validated.

### Acceptance of new research work

Each result names its versioned scenario, measures, information budgets,
split, code revision, settings and digests, commands and known limitations.
Keep original manifests and reports; a change to the experimental contract
creates a new version. Run a small headless end-to-end QA case before a
full held-out run and record relevant tests and failures. Reuse the
benchmark report and figure generator and add a guide only where it
helps another contributor reproduce the result. Follow decision 0063
for generated data and external licences. Do not gate a climate-only
experiment on crop-model improvements or claim measured greenhouse
benefits from synthetic outcomes.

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
