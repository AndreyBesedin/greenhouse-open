# Research

Work the [research priorities](../docs/roadmap/research-validation-priorities.md)
call for that is not part of the packages: nothing in `greenhouse_sim`,
`greenhouse_protocol` or `greenhouse_adapters` imports it.

- [`reproductions/`](reproductions/): published models reproduced on
  their own, each compared with a pinned reference implementation on the
  same drivers (decision 0060, milestone A). `tests/test_reproductions.py`
  holds each to its reference.
- [`baselines/`](baselines/): what a baseline is held to, worked out
  apart from it (decision 0081):
  [`katzin_2021_controls/`](baselines/katzin_2021_controls/README.md),
  GreenLight's controls for Katzin (2021) on a made-up day, the
  conventional controller's expected values; and
  [`agc4_reference_setpoints/`](baselines/agc4_reference_setpoints/README.md),
  AGC4's Reference compartment's setpoints by hour of the day over a
  stated week, the grower's practice baseline's table.
- [`validation/`](validation/): what measured data hold for a model to
  be held to (item 5), counted file by file.
  [`agc4/`](validation/agc4/README.md) profiles the two AGC4 archives,
  builds the hourly drivers decision 0076 runs the tomato models on, runs
  the models on them, calibrates each on the 2023 pre-trial, and tests
  each once on 2024's fruit: both predict too little, and neither beats
  the pre-trial's crop as a baseline.
- [`integrations/`](integrations/): what the run's way of driving a
  reproduced model changes of it (decision 0062, milestone B), measured
  against the reproduction's forcing and against a reference's
  greenhouse. [`driver_profiles/`](integrations/driver_profiles/README.md)
  measures the first driver profile for both tomato models.
- [`modelica/`](modelica/README.md): OpenModelica in its container, with
  TiGwerLib and the libraries it uses, pinned, for the Modelica comparison
  (item 6), a check that builds and simulates a day of TiGwerLib's
  global model, the reproduction of the indoor climate of the paper
  it was published with, Sourisseau et al. (2026), and the simulator's
  indoor temperature compared with it on matched inputs: it agrees on no
  day by the paper's bar, colder in January and warmer on July's days,
  with five of TiGwerLib's processes recorded as blockers.

- [`benchmarks/`](benchmarks/climate_spring_v1/README.md): the first
  benchmark's held-out run, `climate-spring` version 1, stated before it
  runs: its experiments, settings, comparator and conditions, how it runs,
  what is kept, and what happens if something goes wrong; beside it, the
  same policies' runs on the benchmark's tuning conditions with their
  report, and the held-out run's report, as written, with the time it took
  and what it shows. [`benchmarks/figures.py`](benchmarks/figures.py)
  draws a run's figures from its report and its records.
  [A sensor-offset experiment](benchmarks/climate_spring_air_bias_v1/README.md),
  stated before it runs: the same policies on three benchmarks alike but
  for the house's air temperature sensors' bias, each policy paired with
  itself at no offset by [`benchmarks/air_bias.py`](benchmarks/air_bias.py),
  and its held-out run's three reports and comparison, as written, with
  the time it took and what it shows.
  [A matched learning policy](benchmarks/climate_spring_learning_v1/README.md),
  stated before it trains: a small network trained with PPO on the
  benchmark's own runs through the runner, given only the matched
  policies' inputs ([`learning/`](learning/__init__.py)), its networks
  picked on the tuning conditions, then run on the sensor-offset
  experiment's held-out conditions beside the matched policies; its
  training, its networks, and its held-out run's three reports and
  comparison, as written, with the time it took and what it shows.

The memos that plan this work are in [`docs/research/`](../docs/research/README.md).
