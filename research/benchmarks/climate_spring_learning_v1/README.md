# A matched learning policy, stated before it trains

How a small learned climate policy, trained on the benchmark's own runs and
given only what the matched policies are given, compares with them on
conditions it has never seen (the research priorities'
[next experiments](../../../docs/roadmap/research-validation-priorities.md#next-policies-and-recorded-observations),
item 4). What it reads and sets, how it is trained, how its networks are
picked and what runs held out: stated here and merged before it trains, so
that nothing in it is chosen from its results (decision 0081). A negative
result is a result.

## The policy

`research.learning.policy:LearnedPolicy`, version 1, run as any policy
is, by the runner, through the policy port:

- **What it is given:** the matched policies' budget, `observations_only`:
  the house's and the weather station's sensors every minute, its heat
  meter every hour, and the clock. No true state, no forecast and nothing
  the evaluator measures.
- **What it reads** at each decision
  ([`features.py`](../../learning/features.py), version 1), 16 numbers,
  each scaled by a fixed physical centre and scale, never by anything a run
  measured:
  - the house's air temperature (its two sensors' latest readings and the
    mean of the readings since the last decision), relative humidity, CO₂
    and light;
  - the outside air's temperature and humidity, and the wind's speed;
  - the heat its meter counted in its latest hour;
  - the time of day, whether the day's band holds, and how far the air
    reads from the foot and the top of the band in force;
  - the levels it last set.
- **What it sets,** every 5 minutes: the heater's level and the roof
  vents', each rounded to 0.1, the fans running while the vents are open,
  as the thermostat's circulation does. A device is set only when its
  level changes.
- **Its network:** two hidden layers of 64, `tanh`, giving the two levels
  from outputs in [−1, 1]; at evaluation, the mean of what it learned,
  so the same readings give the same levels. It runs on NumPy alone, from
  a file of networks named in its settings by its path and SHA-256; the
  runner records the file's digest in every record. Each training seed
  gives one network, and an experiment's trial at seed *n* runs training
  seed *n*'s.

## Its training

[`train.py`](../../learning/train.py) `run`, with the settings in
[`training.json`](training.json):

- **Algorithm:** PPO, as stable-baselines3 2.9.2 implements it, on PyTorch
  2.11.0 for the processor and gymnasium 1.4.0: the `learning` dependency
  group (`uv sync --group learning`), pinned in `uv.lock`.
- **Episodes:** climate-spring version 1's: its house, sensors, goals,
  seven days and warm-up, run by the runner from the benchmark's own
  experiment file and stepped by the learner one decision at a time
  ([`episodes.py`](../../learning/episodes.py)). There is no second
  simulator. A decision waits for the learner however long it takes,
  where an evaluation's has the benchmark's 10 s.
- **Conditions:** each episode on a condition drawn from seeds 1001 to
  1200, which no run has used.
- **Reward:** after each decision, what the benchmark's priced score
  weighs (the heat, and the K·h and %·h outside the bands and the humidity
  limit), as the policy's own sensors read it and its meter counts it, at
  the benchmark's prices, negated and multiplied by 100. Summed over an
  episode, it is the priced score as the sensors read it, from the run's
  start rather than after its warm-up. The house's air is never read in
  training: there is no privileged signal to declare. The runner gives a
  policy nothing after its last decision, five minutes before the run's
  end, so training counts neither those minutes nor the meter's last hour,
  counted at the end; the policy's inputs do not tell that hour from the
  same hour on another day.
- **Its settings:** 1,000,000 decisions for each of three training seeds,
  0, 1 and 2, each with 8 episodes at once; PPO's other settings in
  `training.json`, stable-baselines3's defaults but for the rollout (288
  decisions, a day, per episode), the batch (576), the outputs' initial
  spread (`log_std_init` −0.5) and the reward's scale, each set from the
  benchmark's day and its prices, not from a run's score.
- **What each training run writes:** a checkpoint of its network once
  every 100,000 decisions, after PPO's update on the rollout that reached
  them, and at its end; its learning curve, every episode's
  return and what it counted (`monitor.csv`); the settings' digest,
  the libraries' versions and the time it took (`training.json`); and,
  at every seventh rollout's start, when every episode under way has just
  started, the state it would go on from if its machine stopped it
  (`resume/`): the learner, its optimiser and its counters, and where each
  of its draws stood.

## The pilot

The pilot, `training.json` but for 23,040 decisions a seed (10 of PPO's
updates), ran from this statement's branch on the machine that trains,
the three seeds at once:
- **Time:** 17 minutes. With 24 episodes at once, each of 2,016 decisions
  took 12.7 minutes; PPO's updates took 5 s of the 17 minutes.
- **Size:** its processes held 19 GB at most.
- **Outcome:** every episode completed, and each checkpoint's network gave
  the trained policy's own outputs.

The training is therefore about 12 hours. The pilot sizes it and is used
for nothing else; its results are not kept.

## Picking the networks

`train.py` `validation` writes the experiment that runs every checkpoint of
the three training runs, through the runner as an evaluation is, with its
10 s budget, on climate-spring v1's four tuning conditions (seeds 1 to 4).
`train.py` `select` picks, for each training seed, the checkpoint with the
lowest mean priced score there, the earlier on a tie, and writes the
networks picked into one file, `networks.json`, with each checkpoint's
scores (`selection.json`). The held-out conditions take no part.

## What runs held out

The networks picked, `networks.json`, the learning curves and the
selection, and the held-out experiments written from them by `train.py`
`held-out`, are committed in a pull request merged before the held-out
run, which runs from its merge commit. The held-out experiments are the
sensor-offset experiment's
([its statement and result](../climate_spring_air_bias_v1/README.md)):
the same benchmarks, `climate-spring-air-bias-{minus-0-5,0,plus-0-5}`
version 1, layouts and conditions, seeds 201 to 210, with the learned
policy alone in them, one trial for each training seed: 30 episodes at
each offset, 90 in all.

Those conditions are held out from the learned policy: its training draws
seeds 1001 to 1200, and its networks are picked on seeds 1 to 4. They are
not new: the matched policies' results on them are published, and are
what it is compared with. Its settings were set before any learned
policy's run and from none of those results.

## What is compared

At each offset, one report, with the comparator P3
(`python -m greenhouse_sim.evaluation report`), of the sensor-offset
experiment's records of the five matched policies at that offset, as its
held-out run wrote them, and the learned policy's. The report names the
software that ran each. Each condition's value of the learned policy is
the mean of its three training seeds' trials, before any paired inference.
Across the offsets, `research.benchmarks.air_bias compare` pairs each
policy with itself at no offset, the learned one among them.

The comparison: the learned policy's priced score, heat and time outside
its bands against the conventional controller's (P3) and the others',
condition by condition, with the reports' own intervals; and how half a
kelvin of sensor offset moves it. Nothing is predicted. A learned policy
that heats less and stays longer outside its bands, or one that learns
nothing useful, is reported as it is.

## How it runs

On one machine, the one that ran the pilot, from the repository's root,
with the `learning` group, from a commit of `main` that each run's
`training.json` names: the three training runs at once, then the
validation of their checkpoints (24 episodes at a time), the selection,
and the held-out experiments' files:

```sh
L=research/benchmarks/climate_spring_learning_v1
A="--authorisation research/benchmarks/climate_spring_v1/held_out/authorisation.json"
for seed in 0 1 2; do
  python -m research.learning.train run $L/training.json --seed $seed --out OUT/seed$seed &
done
wait
# A run its machine stopped, from the same commit, until it ends:
# python -m research.learning.train run $L/training.json --seed $seed --out OUT/seed$seed --resume
python -m research.learning.train validation $L/training.json OUT/seed0 OUT/seed1 OUT/seed2 --out OUT/validation.json
python -m greenhouse_sim.experiment $A run OUT/validation.json --out OUT/validation --jobs 24
python -m research.learning.train select $L/training.json OUT/validation --out $L
mkdir $L/curves; for seed in 0 1 2; do cp OUT/seed$seed/monitor.csv $L/curves/seed$seed.csv; done
python -m research.learning.train held-out $L/training.json $L/networks.json --out $L/held_out
```

Then, from the commit that merges those files, the held-out run, with the
sensor-offset experiment's records of the matched policies in `MATCHED`:

```sh
for offset in minus_0_5 0 plus_0_5; do
  python -m greenhouse_sim.experiment $A run $L/held_out/offset_$offset.json --out OUT/learned_$offset --jobs 10
done
for offset in minus_0_5 0 plus_0_5; do
  python -m greenhouse_sim.evaluation report MATCHED/$offset OUT/learned_$offset --comparator 3 --out OUT/report_$offset
done
python -m research.benchmarks.air_bias compare OUT/report_*/report.json --out OUT/comparison
```

## What is kept

- In this directory: the settings (`training.json`); then the networks
  picked, the learning curves and the selection, and the held-out
  experiments; then each report's `report.md` and the comparison's
  `comparison.md`, as written, with the time each step took.
- Nothing else the runs write is stored here: the checkpoints but those
  picked, the validation's and the held-out run's records and scores, and
  the reports' JSON are reproduced from the commits that made them and
  these files.

## If something goes wrong

- A training run the machine stops goes on from the last state it kept
  (`run --resume`), from the commit and with the libraries it started
  with; `train.py` refuses others. The episodes started since that state
  are played again from their start, as they were played, so its
  checkpoints and learning curve are those of a training never stopped
  ([`tests/test_learning.py`](../../../tests/test_learning.py) stops a
  short one and checks it). A run stopped before it kept a state is run
  again from the start. The result says so, and from which decisions each
  run went on.
- A run that fails in the code stops. It is not the result: the fault is
  fixed in a pull request, and a new statement is merged before training
  again.
- A held-out episode over its compute budget is skipped, as the benchmark
  says, and counted in the report; it is no reason to run again.
