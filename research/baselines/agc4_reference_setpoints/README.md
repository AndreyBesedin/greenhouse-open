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
ventilation temperature
setpoints and its humidity deficit setpoint, by hour of the day, read
through the dataset's adapter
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
  planted on 3 September, was seven weeks old, near the end of its 11 weeks.
  The weather in the period is the site's, not the model's.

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
