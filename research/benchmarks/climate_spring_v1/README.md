# The first benchmark's held-out run, stated before it runs

What runs on `climate-spring` version 1's held-out conditions, how, and
what is kept: stated here and merged before the run, so that nothing in
it is chosen from its results (P25.11, decision 0081). The run happens
once. Its report is committed as written beside this statement, with the
time it took; everything else it writes is reproduced, not stored.

## The benchmark

`climate-spring` version 1, packaged in `greenhouse_sim.benchmarks`,
SHA-256 `80bf2cab33524d5cf62cb6a37916c8b01052abaf7bdcf5e23e9959d00acbf6c6`:
the benchmark greenhouse for 7 days, its first day a warm-up, its goals
the air between 18 and 26 °C by day and 15 and 20 °C by night, below
90 % relative humidity, and as little heat as will do; every policy given
its sensors' readings every minute and 10 s of the runner's timer for each
decision.

## The conditions

Its ten held-out conditions, seeds 101 to 110, in its order, each once.
None of them has been run before this statement.

## What runs

Three experiments, each a file in [`held_out/`](held_out/), each naming
the benchmark by its digest, and the runner refusing any that departs
from it. Every setting is stated below with where it comes from. Each was
fixed before the tuning runs (below), was not changed after them, and
does not change after this statement.

[`held_out/matched.json`](held_out/matched.json), `climate_spring_held_out`,
the matched policies, given only the house's sensors and the clock:

| Place | Policy | Settings | Where they come from |
| --- | --- | --- | --- |
| 0 | `nothing_on` | none | nothing to set: every device stays where the run starts it |
| 1 | `naive_heating` | heater on below 15 °C, off above 17 °C | example 03's rule and its band, which holds the night goal's foot |
| 2 | `thermostat_and_vents` | heating to 19 °C by day and 16 °C by night; venting above 25 °C by day and 19 °C by night; its other settings its defaults | each line 1 K inside the goal's band, by day and by night |
| 3 | `katzin_2021_controls` | its day told by the roof's PAR sensor, `par_roof`; its other settings its defaults | the house has several PAR sensors, and the rules read one; the lines are GreenLight's |
| 4 | `agc4_reference_setpoints` | its defaults | AGC4's Reference compartment's setpoints by hour of the day, as packaged |

Policy 3, the conventional controller, is the comparator: each other
matched policy's differences are paired with its own by condition.

[`held_out/loops.json`](held_out/loops.json),
`climate_spring_held_out_loops`: the privileged reference,
`controller-loops`, the house with its own controller's loops, reading its
true air, run by `controller_loops`, which keeps everything.

[`held_out/nmpc.json`](held_out/nmpc.json), `climate_spring_held_out_nmpc`:
the oracle reference, `economic-nmpc`, the published economic controller,
`economic_nmpc`, given the weather to come, its house model the packaged
`economic_nmpc.house.v1.json`, which every record digests. It reads the
house's air as the matched policies do, from the mean of its sensors'
latest readings, carried on between readings by its house model. That
mean reads about 0.25 K warm at night, so the controller holds the true
night air just under the night goal's foot: on the four tuning conditions
it was outside the night band by 16 to 17 K·h, against a tolerance of 6.
It is run as it is, and the result shows that cost.

The references are shown beside the matched policies and never ranked
with them.

## How it runs

From the commit on `main` that merges this statement, which every record
names, in a checkout with the optional extra `nmpc`
(`uv sync --all-packages --extra nmpc`), on one machine, from the
repository's root, the three experiments at once, each in a directory of
its own that is empty before it starts, 20, 4 and 4 episodes at a time, as
the tuning runs were (below); then the report, once all three have ended:

```sh
H=research/benchmarks/climate_spring_v1/held_out
A="--authorisation $H/authorisation.json"
python -m greenhouse_sim.experiment $A run $H/matched.json --out OUT/matched --jobs 20 &
python -m greenhouse_sim.experiment $A run $H/loops.json --out OUT/loops --jobs 4 &
python -m greenhouse_sim.experiment $A run $H/nmpc.json --out OUT/nmpc --jobs 4 &
wait
python -m greenhouse_sim.evaluation report OUT/matched OUT/loops OUT/nmpc --comparator 3 --out OUT/report
```

So the economic controller's decisions are timed under the load they were
on the tuning conditions, where its slowest took 6.6 s of its 10 s.

## The tuning runs

The same policies, with the same settings, on the benchmark's four tuning
conditions, seeds 1 to 4: the files in [`tuning/`](tuning/), run from
`main` at c8916c01 on one machine, the three experiments at once (20, 4
and 4 episodes at a time), in 38 minutes. Their report is
[`tuning/report/report.md`](tuning/report/report.md), as written. No
decision was skipped, every action given was carried out, and every
decision was given readings. The 28 records are those of an earlier run of
the same files, digest for digest.

On these conditions, at the stated prices, the grower's proxy has the
lowest priced score of the matched policies, and the interval of the
thermostat's difference from the conventional controller holds zero. The
privileged reference's is the lowest of all. The economic controller gives
the least heat but is outside the night band on every condition (above).

## What is kept

- In this directory: the report, `report.md`, as written, and the time
  the run took.
- In the report: every record's SHA-256, each experiment file's, the
  benchmark's and the commit that ran it.
- Nothing else the run writes is stored: the records (some 1 GB), each
  episode's scores and the report's JSON are reproduced from that commit,
  these files and the commands above. Each record replays to its digest
  with `python -m greenhouse_sim.experiment check`, and
  `python -m greenhouse_sim.experiment score` scores it again.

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
7f89f80c, which ran it.

It ran as stated, from that commit, on one machine, the three experiments
at once, 20, 4 and 4 episodes at a time, in 1 hour 21 minutes from its
start to its last episode: the matched policies' experiment 66 minutes,
the privileged reference's 9 and the economic controller's 81; the report
took 13 s more. Its records are 1.06 GB, the matched policies' 798 MB,
the economic controller's 256 MB and the privileged reference's 1.4 MB,
none of them stored. Its report is
[`held_out/report/report.md`](held_out/report/report.md), as written.

Nothing went wrong: no episode was stopped or failed, so each of the 70
ran once. No decision was skipped, every action given was carried out,
and every decision was given readings. The economic controller's slowest
decision took 7.0 s of its 10 s.

On these ten conditions, at the stated prices, the conventional
controller (P3) has the lowest priced score of the matched policies,
1.33 EUR m⁻² on average, and the grower's proxy (P4) the next, 1.36: the
interval of their difference, −0.09 to 0.14, holds zero, and at half the
penalty prices the proxy ranks first. The proxy gives 3.4 MJ m⁻² less
heat (3.0 to 3.7) and is longer outside the day band, by 4.5 K·h (1.1 to
7.5): it meets the day's tolerance on none of the conditions, the
controller on eight. The thermostat's priced score (P2) is above the
controller's, by 0.29 (0.07 to 0.50): it gives 6.9 MJ m⁻² less heat but
is outside the night band on nine conditions of ten. On the tuning
conditions the proxy ranked first and the thermostat's difference held
zero; on the held-out ones, neither holds.

The privileged reference's priced score is the lowest of all, 1.01, and
it is outside the band 2.3 hours on average. The economic
controller gives the least heat, 31.0 MJ m⁻², against the conventional
controller's 43.1, and is outside the night band on every condition, by
13.9 to 19.6 K·h, as on the tuning conditions. The crop model predicts no
harvest within the 7 days for any policy.

## Its records, run again

After the run, on the machine that ran it, each record was run again from
release v0.9.0, from what it names (`python -m greenhouse_sim.experiment
check`), 24 at a time. A restart of the machine stopped the check after 26
records, and it went on with the other 44. Each of the matched policies'
50 records and the privileged reference's 10 replays to its digest. None
of the economic controller's 10 does.

Its decisions depend on more than a record names:

- Given the same readings, its solver can come to a level on the other
  side of a rounding. On condition 0 its 834th decision opens the vents
  to 0.45 in the record and to 0.5 again, and its decisions differ from
  there. IPOPT, through CasADi, solves on threads of its own, whose order
  most likely moves it.
- On a loaded machine a decision can take more than its 10 s, and is
  skipped, as the benchmark says.

Run again whole from 7f89f80c, its ten episodes at once on that machine
with nothing else, in 51 minutes, 7 of its 10 records came out digest for
digest. Condition 0's came out as in four replays before it, by the
rounding above. Conditions 2 and 5 had 3 and 2 decisions skipped, their
slowest taking 10.3 and 11.4 s. On those three its scores moved in the
third or fourth figure at most, such as its heat on condition 5, from
18.61 to 18.60 MJ m⁻². Its priced score and its K·h outside the night
band are the report's on every condition, and its mean heat is too, to
every figure the report gives. What the report says of it holds; its
records do not replay to their digests.

## Its figures

Drawn after the run, from its report and its records, by
[`figures.py`](../figures.py), in a checkout synced as above, from the
repository's root, `OUT` being the run's directory:

```sh
H=research/benchmarks/climate_spring_v1/held_out
python -m research.benchmarks.figures traces OUT/report/report.json OUT/matched OUT/loops OUT/nmpc \
    --condition 0 --policies P2 P3 P4 controller-loops \
    --authorisation $H/authorisation.json --jobs 4 --out OUT/traces
python -m research.benchmarks.figures draw OUT/report/report.json --traces OUT/traces \
    --highlight P2 P3 P4 --out OUT/figures
```

- `priced` and `trade_off` are drawn from the report alone. The policies
  highlighted are the matched ones the result compares: the thermostat
  (P2), the conventional controller (P3), the comparator, and the
  grower's proxy (P4).
- `air` shows condition 0, seed 101, taken for being the first, not for
  what it shows: the three highlighted policies and the privileged
  reference. Their four episodes ran again at once in 18 minutes on the
  machine that ran them, each to its record's digest. The economic
  controller's is not drawn: its record on that condition does not
  replay to its digest (above), and a trace is read only from one that
  does.

Like the records, the traces and the figures are not stored here.

## What the result shows, and what it does not

How each policy did in this simulator's benchmark greenhouse, on ten
conditions of its weather, not in a greenhouse. The priced score's
penalties are a convention the benchmark states. The harvest is the crop
model's prediction, reported and never compared.
