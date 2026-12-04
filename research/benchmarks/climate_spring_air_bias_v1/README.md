# A sensor-offset experiment, stated before it runs

How a systematic error in the house's air temperature readings moves the
matched policies' heat and their air's time outside its bands (the
research priorities'
[next experiments](../../../docs/roadmap/research-validation-priorities.md#next-experiments-and-their-gates),
item 3). What runs, how, and what is kept: stated here and merged before
the run, so that nothing in it is chosen from its results (decision 0081).
The held-out run happens once. Its reports and its comparison are
committed as written beside this statement, with the time it took.

## The benchmarks

Three benchmarks, packaged in `greenhouse_sim.benchmarks`, one at each
offset of the house's two air temperature sensors from their nominal bias,
written by [`air_bias.py`](../air_bias.py):

| Offset | Benchmark, version 1 | Layout of `benchmark_greenhouse` | SHA-256 |
| --- | --- | --- | --- |
| −0.5 K | `climate-spring-air-bias-minus-0-5` | `air_bias_minus_0_5` | `b1d7cdc7f1e63933d38a5aefaa2800937cf9e076e90aec7fd65c555f64bf08fa` |
| 0 | `climate-spring-air-bias-0` | `default` | `8cdfcbf3ef854fd075f1afe1e0f2a6ee6266657b2c7c123c25a35d8f320f26b7` |
| +0.5 K | `climate-spring-air-bias-plus-0-5` | `air_bias_plus_0_5` | `a92aa60ce6c460ecfe44331fee11ccd41f2b3abf6e9060637e0f96a985ef6d50` |

Each is `climate-spring` version 1 in everything but these:

- **Its sensors.** The front sensor's bias, nominally 0, and the back
  one's, nominally +0.5 K, are each moved by the offset. Their noise,
  rounding, drift, dropout and delay stay as they are, and so does every
  other sensor.
- **Its held-out conditions:** seeds 201 to 210, which no run has used.
  climate-spring v1's are published, and a result on them would not be
  held out.
- **No reference.** It states none.

Its house, goals, measures, prices, episodes and tuning conditions are
climate-spring v1's. A test holds each file to the command that writes it.
A run's sensors draw their noise and dropout from its seed before the bias
is added, so an offset moves the readings and nothing else. A test checks
this on the house open-loop for its first two hours on seed 201: each
temperature reading moves by the offset, and every other reading, every
moment a reading is taken or delivered, and the air the sensors sample stay
as they are.

## What runs

At each offset, one experiment of climate-spring v1's five matched
policies, given only the house's sensors and the clock, with the settings
its held-out run gave them, so that each keeps its label:

| Label | Policy | Settings |
| --- | --- | --- |
| P0 | `nothing_on` | none |
| P1 | `naive_heating` | heater on below 15 °C, off above 17 °C |
| P2 | `thermostat_and_vents` | heating to 19 °C by day and 16 °C by night; venting above 25 °C by day and 19 °C by night |
| P3 | `katzin_2021_controls` | its day told by the roof's PAR sensor, `par_roof` |
| P4 | `agc4_reference_setpoints` | its defaults |

The files are in [`held_out/`](held_out/), one for each offset, each
naming its benchmark by its digest and its layout; the runner refuses any
that departs from it. [`pilot/`](pilot/) holds the same experiments on the
first tuning condition, seed 1, which sized the run (below).

P0 sets nothing, whatever it reads, so it must come out the same at every
offset on every measure but its decisions' times, which are the runner's
clock. If it does not, the run is not the result.

## What is compared

Each policy at −0.5 K and at +0.5 K against itself at no offset, paired by
condition: the difference on each condition, its mean over the ten, and its
95 % interval, by a percentile bootstrap over the conditions with the
reports' own 10 000 resamples from seed 0. Each benchmark's report gives
every measure. The comparison pairs every whole measure the benchmarks
compare, among them:

- the heat given (MJ m⁻²);
- the air outside the day band and the night band (K·h), and the hours
  outside each (h);
- the humidity above its limit (%·h);
- the priced score at the stated prices (EUR m⁻²);
- the decisions skipped.

Each report also gives its feasibility counts and its matched policies'
differences from P3 at its own offset. The crop model's harvest, which the
benchmarks report and never compare (decision 0081), stays in the reports
and is not paired.

**What is expected,** stated before the run and not a result: a policy
that holds the air at a line by its sensors reads it warmer than it is when
they read high, so it heats less and holds the true air lower. At +0.5 K,
less heat, and more K·h below the night band for the policies that hold
the air close to its foot (P3 and P4); at −0.5 K, the reverse. How much,
and whether a policy's ranking moves, is what the run measures.

## How it runs

From the commit on `main` that merges this statement, which every record
names, on one machine, the one that ran climate-spring v1's held-out run,
from the repository's root: the three experiments at once, each in a
directory of its own that is empty before it starts, 8 episodes at a time,
24 in all; then a report on each, and the comparison, once all three have
ended:

```sh
E=research/benchmarks/climate_spring_air_bias_v1/held_out
A="--authorisation research/benchmarks/climate_spring_v1/held_out/authorisation.json"
for offset in minus_0_5 0 plus_0_5; do
  python -m greenhouse_sim.experiment $A run $E/offset_$offset.json --out OUT/$offset --jobs 8 &
done
wait
for offset in minus_0_5 0 plus_0_5; do
  python -m greenhouse_sim.evaluation report OUT/$offset --comparator 3 --out OUT/report_$offset
done
python -m research.benchmarks.air_bias compare OUT/report_*/report.json --out OUT/comparison
```

## The pilot

The pilot at +0.5 K, `pilot/offset_plus_0_5.json`, ran from this
statement's branch on a laptop, two episodes at a time:
- **Time:** its five episodes took 60 minutes and 1.4 hours of processor
  time, from about 3 minutes for P0 and P1 to between 17 and 25 minutes for
  P2 to P4.
- **Size:** its largest process held 0.9 GB, and its records 80 MB.
- **Outcome:** every episode completed. P0 at no offset on the same
  condition gave the same value as at +0.5 K on each of its 26 measures,
  but for its decisions' times.

The held-out run, 150 episodes, is therefore about 43 hours of processor
time: some 3 hours at 24 at a time, and some 2.4 GB of records. The pilot
is used to size the run and for nothing else, and its results are not
kept; its condition is a tuning one, not held out.

## What is kept

- In this directory: each report's `report.md` and the comparison's
  `comparison.md`, as written, and the time the run took.
- In each report: every record's SHA-256, each experiment file's, the
  benchmark's and the commit that ran it.
- Nothing else the run writes is stored here: the records, each episode's
  scores and the reports' JSON are reproduced from that commit, these files
  and the commands above. Each record replays to its digest with
  `python -m greenhouse_sim.experiment check`.

## If something goes wrong

- An episode the machine stops, by a restart or a power cut, is run again
  from the start: its experiment is started again in an empty directory,
  and the result says so.
- An episode that fails in the code stops its experiment. That run is not
  the result: the fault is fixed in a pull request, and a new statement is
  merged before the experiment runs again.
- A decision over its compute budget is skipped, as the benchmark says,
  and counted in the report (`decisions-skipped`); it is no reason to run
  again.
