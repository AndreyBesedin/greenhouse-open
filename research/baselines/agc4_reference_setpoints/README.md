# A grower's practice: AGC4's Reference compartment's setpoints by hour

The grower's practice baseline (P25.8, decision
[0081](../../../docs/decisions/0081-a-benchmarks-measures-are-versioned-definitions-frozen-before-its-baselines-and-a-baseline-carries-its-provenance.md))
drives the conventional controller's rules (`katzin_2021_controls`) with
the setpoints a grower ran a greenhouse at: those of the Reference
compartment, 3.06, of the 4th Autonomous Greenhouse Challenge (AGC4, 2024,
[10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1](https://doi.org/10.4121/fa102772-32db-4b30-bace-12f2016722ce.v1),
CC BY 4.0, Wageningen University & Research, via 4TU.ResearchData), run
by the authors of the challenge's paper (Maree et al. 2025, §2.1,
[10.3390/s25144321](https://doi.org/10.3390/s25144321)): its heating and
ventilation temperature setpoints and its humidity deficit setpoint, by
hour of the day, read through the dataset's adapter
(`greenhouse_adapters.wur.agc4_challenge_2024`). It is a proxy, labelled
so: a logged trace of a grower's setpoints, never a counterfactual of what
that grower would have done in the benchmark's house.

## The period, stated before the setpoints were read

- **20 to 26 October 2024:** seven local days, from 00:00 on 20 October to
  00:00 on 27 October, Europe/Amsterdam time, UTC+02:00 throughout, so
  2,016 moments five minutes apart.
- **Why:** the benchmark, `climate-spring` version 1, is a spring week, 15
  to 21 April, under its scenario's seasonal weather, whose year is
  symmetric about its warmest day, half a year after its coldest, 20
  January. The challenge ran from 3 September to 21 November 2024: it has
  no spring. Of its weeks, the one whose days that same model gives the
  spring week's temperatures, day by day, is 20 to 26 October: each day's
  coldest from 6.7 down to 6.1 °C and warmest from 14.0 down to 13.1 °C,
  where 15 to 21 April run from 6.1 up to 6.7 °C and from 13.1 up to
  13.9 °C. The heating and ventilation setpoints answer the cold outside
  most of all, and so does the heat the benchmark measures. The week also
  ends before the clocks changed, at 03:00 on 27 October, so that each of
  its days has 24 hours and each hour of the day is one hour.
- **What it does not match:** the day's length, 10.1 to 9.8 hours of
  daylight at Bleiswijk, where 15 to 21 April have 13.8 to 14.2; the
  compartment's lamps lengthen its day. Its crop, dwarf tomatoes in pots
  from 3 September, harvested on 15 November, was seven weeks into its ten
  and a half. The weather in the period is the site's, not the model's.

## Its coverage, counted first

- **A gap** is a moment of the period at which a setpoint has no value:
  its cell empty, or its row missing. The adapter writes no observation
  for an empty cell.
- **The proxy waits,** and this folder records why, if any of the three
  setpoints misses more than 10 % of the period's 2,016 moments, or has a
  value at fewer than half of any hour of the day's 84 moments (seven days
  of twelve).

## The table

For each hour of the local day, 0 to 23, and each of the three setpoints:
the median of its values at the period's moments within that hour, and
how many of its 84 moments are gaps.

## What it found

- **Coverage:** none of the three setpoints misses a moment of the period:
  2,016 values each, no gap, where over the whole challenge the
  compartment's file misses about 6 % of its rows for each
  ([`profile.json`](../../validation/agc4/profile.json)). The proxy need
  not wait.
- **The table:** heating to 18 °C from 21:00 to 08:00, rising from 09:00
  to 21.6 °C at noon and 13:00, falling through the afternoon to 17 °C at
  19:00 and 17.1 °C at 20:00; the ventilation setpoint 2 K above the
  heating setpoint at every hour; the target humidity deficit 2.1 to
  2.2 g/m³ by night, rising to 2.9 g/m³ at 13:00. Held at 20 °C, a
  deficit of 2.2 g/m³ is 87.3 % relative humidity, about GreenLight's
  87 %.

## Running it again

    greenhouse-data prepare wur agc4-2024 --profile dev
    python -m research.baselines.agc4_reference_setpoints.setpoints \
        > greenhouse_sim/greenhouse_sim/baselines/agc4_reference_setpoints.json

[`setpoints.py`](setpoints.py) reads the 2024 time-series archive where
`prepare` put it, checked against its manifest's checksum, and the
Reference compartment's `timeseries/reference.csv` through the adapter's
`parse_timeseries`; it counts the coverage first, and writes the table only
if the rule above holds, exiting 1 and saying why otherwise. Byte for byte
the same on every run, in about five seconds.
`tests/test_agc4_reference_setpoints.py` holds its arithmetic to miniature
archives, and, where the archive has been fetched, the packaged table to
the adapter's setpoints over the period (marked `slow`): the baseline's
reference test.

## Where the table is, and why

The archive is fetched, never committed (decision
[0063](../../../docs/decisions/0063-a-data-file-is-generated-committed-or-fetched-by-one-rule.md),
rule 1: a publisher's dataset). The table derived from it is committed
beside the baseline that reads it,
`greenhouse_sim/greenhouse_sim/baselines/agc4_reference_setpoints.json`
(6.8 KB): a package reads it when it runs, which rule 5 keeps from being
fetched; rule 2 cannot make it, as it needs the fetched archive; so rule 3
applies. It holds statistics computed from the dataset, 24 hours of three
medians and their gaps, not its rows. It names the command that writes it,
and carries the dataset's attribution, its licence and the changes made,
as CC BY 4.0 asks; the repository's `NOTICE` says so too.
