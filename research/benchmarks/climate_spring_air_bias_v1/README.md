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

## The run

Written after the run; everything above is as merged before it, at
50ae1bbf, which ran it.

It ran as stated, from that commit, on one machine, the three experiments
at once, 8 episodes at a time each, in 2 hours 55 minutes from its start
to its last episode and 57.5 hours of processor time, against the pilot's
estimate of 43; the reports and the comparison took 30 s more. Its
records and scores are 2.3 GB, none of them stored. Its reports are
[`held_out/report_minus_0_5/report.md`](held_out/report_minus_0_5/report.md),
[`held_out/report_0/report.md`](held_out/report_0/report.md) and
[`held_out/report_plus_0_5/report.md`](held_out/report_plus_0_5/report.md),
and its comparison
[`held_out/comparison/comparison.md`](held_out/comparison/comparison.md),
as written.

Nothing went wrong: no episode was stopped or failed, so each of the 150
ran once. No decision was skipped, and every action given was carried
out. P0 came out the same at every offset, condition by condition, on 30
of its 32 measures, the harvest among them; the other two are its
decisions' times.

**Heat.** Each policy that heats gave less at +0.5 K and more at −0.5 K,
on every condition: P2, P3 and P4 by 2.0 to 2.2 MJ m⁻² each way, 5.6 % to
6.6 % of their heat at no offset, and P1 by 1.4 to 1.5 MJ m⁻².

**The bands,** each policy against itself at no offset, in K·h:

| Policy | Band | At no offset | At −0.5 K | At +0.5 K |
| --- | --- | --- | --- | --- |
| P2 | night | 14.9 | −6.4 (−7.4 to −5.4) | +9.0 (7.7 to 10.2) |
| P2 | day | 4.6 | −0.8 (−1.1 to −0.6) | +2.0 (1.6 to 2.4) |
| P3 | night | 1.07 | +1.46 (1.15 to 1.77) | −0.40 (−0.48 to −0.32) |
| P3 | day | 7.5 | +4.9 (3.2 to 6.5) | −1.4 (−2.8 to −0.05) |
| P4 | night | 0.29 | −0.06 (−0.21 to 0.10) | +0.93 (0.45 to 1.41) |
| P4 | day | 10.1 | −2.4 (−3.2 to −1.6) | +4.3 (3.8 to 4.9) |

P2 and P4 moved the way the statement expected: their air was longer
outside its bands when their sensors read high, and shorter, or as short,
when they read low. P3 moved the other way, on both bands: at −0.5 K it
gave more heat and its air was longer outside them. It met the day's tolerance on 6 conditions
at no offset and at +0.5 K, and on 2 at −0.5 K; it and P4 met the night's
on all ten at every offset. The thermostat (P2) met the night's on none
at no offset and at +0.5 K, and on 3 at −0.5 K.

**The priced score and the ranking.** At no offset, the grower's proxy
(P4) has the lowest priced score, 1.20 EUR m⁻², then the conventional
controller (P3), 1.23, then the thermostat, 1.40; the intervals of their
differences from P3, −0.12 to 0.05 and −0.01 to 0.33, hold zero. An
offset moved P3 away from the other two:

- **At +0.5 K,** P3 is first, at 1.12, lower by 0.11 (0.07 to 0.15) than
  at no offset; P4 is above it by 0.18 (0.11 to 0.26) and P2 by 0.55
  (0.38 to 0.73), and the order holds at half and at twice the penalty
  prices.
- **At −0.5 K,** P3 is third, at 1.48, higher by 0.25 (0.19 to 0.30); P4
  is below it by 0.30 (0.18 to 0.41) and P2 by 0.25 (0.06 to 0.44), and at
  half the penalty prices P2 ranks first.

P2's, P4's and P1's priced scores rose at +0.5 K, and P2's and P1's fell
at −0.5 K; P4's difference there, −0.02 (−0.04 to 0.01), holds zero. No
policy but P0 had its air above the humidity limit at any offset.

## What the result shows, and what it does not

How an offset of half a kelvin in the house's two air temperature sensors
moved five rule-based policies, in this simulator's benchmark greenhouse,
on ten conditions of its spring weather; not how it would in a
greenhouse, nor at other offsets or with other errors in the readings.

- **The heat** moved as stated before the run, by about the same amount
  each way, on every condition.
- **The ranking** rests on the sensors: at no offset the intervals of P4's
  and P2's differences from P3 hold zero, and half a kelvin either way
  puts the conventional controller first or third.
- **Which side of a band each policy's air left by,** and so why P3's
  moved the other way, is not measured here. The band measures add the
  air below a band and the air above it, and the run keeps neither apart:
  that P2's and P4's air left by the foot, as the statement expected, is
  not shown either. P3's lines say where to look: by night it heats to
  18.5 °C as its sensors read, 3.5 K above the band's foot and 1.5 K below
  its top, and by day it starts venting at 24.5 °C and opens fully at
  28.5 °C, across the band's top at 26 °C. Its episodes run again from
  their records, with `figures.py traces`, give its air, and which side of
  each band it leaves by: [below](#p3s-air-run-again).
- **The crop model's harvest** is reported in each report, and never
  compared.

## P3's air, run again

Written after the result above. P3's 30 held-out episodes, run again from
their records at 50ae1bbf with `figures.py traces`, 24 at a time, in
64 minutes: each replayed to its record's digest, and gives its air every
minute. `figures.py sides` splits each band's K·h into the air below the
band's foot and the air above its top, as the measure scores it, and
checks that the two add to the report's value; all 60 did. Its tables, as
written:
[`held_out/sides_minus_0_5/sides.md`](held_out/sides_minus_0_5/sides.md),
[`held_out/sides_0/sides.md`](held_out/sides_0/sides.md) and
[`held_out/sides_plus_0_5/sides.md`](held_out/sides_plus_0_5/sides.md).

P3, the mean of the ten conditions, K·h (and hours):

| Band | Offset | Below its foot | Above its top |
| --- | --- | --- | --- |
| day | −0.5 K | 0.50 (1.2 h) | 11.9 (19.3 h) |
| day | none | 1.24 (2.3 h) | 6.23 (11.7 h) |
| day | +0.5 K | 2.63 (4.3 h) | 3.40 (6.2 h) |
| night | −0.5 K | 0 | 2.52 (5.3 h) |
| night | none | 0.001 (0.01 h) | 1.06 (2.0 h) |
| night | +0.5 K | 0.08 (0.6 h) | 0.58 (0.9 h) |

- **P3's air left its bands mostly on the warm side:** at no offset, 83 %
  of its K·h outside the day band, and all but a thousandth of the night
  band's, were above the top.
- **The offset moved the warm side most:** from −0.5 K to none to
  +0.5 K, the air above the top fell on every condition, on both bands;
  the air below the foot rose on every condition by day, and by night
  never fell, rising on four. Its sensors reading low, P3 heated more and its air ran
  further over the top; reading high, it ran over less, by more than it
  went under. So its K·h moved the other way from P2's and P4's.
- **Not measured:** why P3's air runs over the top, whether by its heating,
  its venting band or the sun; and which side P2's and P4's air left by,
  whose episodes were not run again.
