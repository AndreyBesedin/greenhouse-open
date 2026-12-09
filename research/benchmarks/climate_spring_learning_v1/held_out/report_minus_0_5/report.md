# Benchmark `climate-spring-air-bias-minus-0-5`, version 1: a report

- **Benchmark:** `climate-spring-air-bias-minus-0-5` version 1, SHA-256 `b1d7cdc7f1e63933d38a5aefaa2800937cf9e076e90aec7fd65c555f64bf08fa`.
- **Scored:** each episode on the benchmark itself.
- **Conditions:** 10 of the benchmark's held-out conditions, the same for every experiment: 0, seed 201, its scenario's weather; 1, seed 202, its scenario's weather; 2, seed 203, its scenario's weather; 3, seed 204, its scenario's weather; 4, seed 205, its scenario's weather; 5, seed 206, its scenario's weather; 6, seed 207, its scenario's weather; 7, seed 208, its scenario's weather; 8, seed 209, its scenario's weather; 9, seed 210, its scenario's weather.
- **Comparator:** P3, `katzin_2021_controls` 1; each other matched policy is paired with it by condition.
- **Statistics:** a stochastic policy's seeds are averaged on each condition, ± their sample standard deviation. A difference's mean over the conditions is given with its 95 % interval, by a percentile bootstrap over the conditions, 10000 resamples from seed 0. A value not comparable is shown as n/c, with its reason, and never averaged.
- **References** are shown beside the matched policies, with what they are given, and never ranked with them nor paired with the comparator.

## Policies

| Policy | Information | Identity | Factory | Settings SHA-256 | Seeds |
| --- | --- | --- | --- | --- | --- |
| P0 | matched | `nothing_on` 1 | `greenhouse_sim.baselines.nothing_on:NothingOn` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | none |
| P1 | matched | `naive_heating` 1 | `greenhouse_sim.baselines.naive_heating:NaiveHeating` | `5898857864be5275326484dda112d541dfc686aa33bcdb919657a08217f9df32` | none |
| P2 | matched | `thermostat_and_vents` 1 | `greenhouse_sim.baselines.thermostat_and_vents:ThermostatAndVents` | `82e0c2bab2cdd378094f64ebff0bade5c0e1978bb3ff8aa7dd95c963b4de5282` | none |
| P3 | matched | `katzin_2021_controls` 1 | `greenhouse_sim.baselines.katzin_2021_controls:Katzin2021Controls` | `b91b73566645b499c753878ccce16d4351c6fcf4bcbe423cf39ff280e4241bdb` | none |
| P4 | matched | `agc4_reference_setpoints` 1 | `greenhouse_sim.baselines.agc4_reference_setpoints:Agc4ReferenceSetpoints` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | none |
| P5 | matched | `learned_climate_policy` 1 | `research.learning.policy:LearnedPolicy` | `b108f4ddeb7609bece36c89406b84cc02cda1caa067e68a0d29d41e8fcd511e1` | 0, 1, 2 |

## Measures compared

### `actions-by-status` v1, of `cancelled` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `executed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 1058 | 1067 | 1110 | 1033 | 1040 | 896 | 973 | 726 | 820 | 1022 | 974.5 |
| P2 | 4730 | 5616 | 5321 | 4229 | 4558 | 5054 | 5142 | 4424 | 4595 | 5297 | 4897 |
| P3 | 8556 | 9491 | 9044 | 7185 | 8190 | 1.064e+04 | 1.008e+04 | 8815 | 1.032e+04 | 9607 | 9192 |
| P4 | 9849 | 1.078e+04 | 1.04e+04 | 8609 | 9492 | 1.194e+04 | 1.149e+04 | 1.022e+04 | 1.164e+04 | 1.119e+04 | 1.056e+04 |
| P5 | 1487 ± 83.14 | 1533 ± 169.5 | 1377 ± 154.6 | 1706 ± 152.7 | 1319 ± 47.76 | 1456 ± 203.5 | 1436 ± 194.3 | 1782 ± 436.5 | 1512 ± 266 | 1653 ± 182.4 | 1526 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -8556 | -9491 | -9044 | -7185 | -8190 | -1.064e+04 | -1.008e+04 | -8815 | -1.032e+04 | -9607 | -9192 | -9785 to -8554 | 10 |
| P1 | -7498 | -8424 | -7934 | -6152 | -7150 | -9749 | -9102 | -8089 | -9497 | -8585 | -8218 | -8837 to -7555 | 10 |
| P2 | -3826 | -3875 | -3723 | -2956 | -3632 | -5591 | -4933 | -4391 | -5722 | -4310 | -4296 | -4828 to -3794 | 10 |
| P4 | 1293 | 1291 | 1351 | 1424 | 1302 | 1294 | 1418 | 1409 | 1324 | 1586 | 1369 | 1320 to 1432 | 10 |
| P5 | -7069 | -7958 | -7667 | -5479 | -6871 | -9189 | -8639 | -7033 | -8805 | -7954 | -7666 | -8279 to -6992 | 10 |

### `actions-by-status` v1, of `failed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `late` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `missed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `refused` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `superseded` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `unconfirmed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `decision-time-largest` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 1.847e-05 | 1.161e-05 | 1.001e-05 | 8.94e-06 | 1.092e-05 | 3.032e-05 | 1.406e-05 | 8.447e-06 | 1.205e-05 | 1.268e-05 | 1.375e-05 |
| P1 | 8.116e-05 | 7.175e-05 | 0.0001495 | 9.058e-05 | 0.0001507 | 0.0001545 | 0.0001261 | 9.086e-05 | 9.869e-05 | 0.0001222 | 0.0001136 |
| P2 | 0.0002199 | 0.0001486 | 0.0001382 | 0.0001631 | 0.0001069 | 0.0002027 | 0.0001394 | 0.000127 | 0.0001392 | 0.0001448 | 0.000153 |
| P3 | 0.0001905 | 0.000316 | 0.000188 | 0.0001612 | 0.0001691 | 0.0001378 | 0.0001379 | 0.0001793 | 0.000416 | 0.0003334 | 0.0002229 |
| P4 | 0.0001869 | 0.0004354 | 0.0002126 | 0.0003804 | 0.0001732 | 0.0001768 | 0.000161 | 0.0003804 | 0.0003674 | 0.0003533 | 0.0002827 |
| P5 | 0.0007193 ± 0.0001118 | 0.0006383 ± 0.0001417 | 0.0007869 ± 7.958e-05 | 0.0007548 ± 2.65e-05 | 0.0008862 ± 0.0002938 | 0.0007907 ± 1.566e-05 | 0.0008635 ± 0.0002143 | 0.000775 ± 7.989e-05 | 0.00083 ± 0.0001313 | 0.000504 ± 0.0002253 | 0.0007549 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -0.0001721 | -0.0003044 | -0.000178 | -0.0001523 | -0.0001582 | -0.0001074 | -0.0001239 | -0.0001708 | -0.0004039 | -0.0003207 | -0.0002092 | -0.0002715 to -0.0001573 | 10 |
| P1 | -0.0001094 | -0.0002442 | -3.854e-05 | -7.066e-05 | -1.839e-05 | 1.675e-05 | -1.186e-05 | -8.841e-05 | -0.0003173 | -0.0002112 | -0.0001093 | -0.0001792 to -4.909e-05 | 10 |
| P2 | 2.931e-05 | -0.0001674 | -4.98e-05 | 1.822e-06 | -6.22e-05 | 6.494e-05 | 1.49e-06 | -5.231e-05 | -0.0002768 | -0.0001886 | -6.996e-05 | -0.0001377 to -1.118e-05 | 10 |
| P4 | -3.628e-06 | 0.0001194 | 2.458e-05 | 0.0002192 | 4.094e-06 | 3.899e-05 | 2.309e-05 | 0.0002011 | -4.86e-05 | 1.989e-05 | 5.981e-05 | 1.071e-05 to 0.0001147 | 10 |
| P5 | 0.0005288 | 0.0003223 | 0.0005989 | 0.0005936 | 0.0007172 | 0.000653 | 0.0007256 | 0.0005958 | 0.0004141 | 0.0001706 | 0.000532 | 0.0004191 to 0.0006262 | 10 |

### `decision-time-median` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 5.622e-06 | 4.012e-06 | 3.675e-06 | 3.573e-06 | 3.881e-06 | 3.611e-06 | 6.56e-06 | 3.471e-06 | 3.928e-06 | 6.041e-06 | 4.438e-06 |
| P1 | 2.482e-05 | 2.435e-05 | 2.539e-05 | 2.558e-05 | 4.055e-05 | 1.322e-05 | 1.447e-05 | 1.346e-05 | 1.26e-05 | 2.324e-05 | 2.177e-05 |
| P2 | 4.127e-05 | 4.043e-05 | 3.2e-05 | 2.793e-05 | 2.76e-05 | 2.971e-05 | 3.875e-05 | 2.685e-05 | 2.493e-05 | 2.454e-05 | 3.14e-05 |
| P3 | 8.486e-05 | 8.794e-05 | 6.012e-05 | 5.581e-05 | 6.943e-05 | 6.754e-05 | 5.763e-05 | 5.444e-05 | 5.388e-05 | 5.287e-05 | 6.445e-05 |
| P4 | 8.452e-05 | 0.0001156 | 9.494e-05 | 8.473e-05 | 8.636e-05 | 9.038e-05 | 8.315e-05 | 7.937e-05 | 7.581e-05 | 7.35e-05 | 8.684e-05 |
| P5 | 0.0001404 ± 6.05e-06 | 0.000156 ± 3.274e-05 | 0.000143 ± 1.147e-05 | 0.000142 ± 4.261e-06 | 0.0001633 ± 4.263e-05 | 0.0001409 ± 3.011e-06 | 0.0001437 ± 3.404e-06 | 0.0001413 ± 3.045e-06 | 0.0001405 ± 2.691e-06 | 0.0001382 ± 9.732e-06 | 0.0001449 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -7.924e-05 | -8.393e-05 | -5.644e-05 | -5.224e-05 | -6.555e-05 | -6.393e-05 | -5.107e-05 | -5.097e-05 | -4.995e-05 | -4.683e-05 | -6.001e-05 | -6.811e-05 to -5.285e-05 | 10 |
| P1 | -6.004e-05 | -6.359e-05 | -3.473e-05 | -3.023e-05 | -2.888e-05 | -5.432e-05 | -4.315e-05 | -4.098e-05 | -4.128e-05 | -2.964e-05 | -4.268e-05 | -5.049e-05 to -3.544e-05 | 10 |
| P2 | -4.359e-05 | -4.751e-05 | -2.812e-05 | -2.788e-05 | -4.183e-05 | -3.783e-05 | -1.888e-05 | -2.759e-05 | -2.895e-05 | -2.834e-05 | -3.305e-05 | -3.847e-05 to -2.782e-05 | 10 |
| P4 | -3.39e-07 | 2.771e-05 | 3.482e-05 | 2.892e-05 | 1.693e-05 | 2.284e-05 | 2.552e-05 | 2.493e-05 | 2.193e-05 | 2.063e-05 | 2.239e-05 | 1.621e-05 to 2.733e-05 | 10 |
| P5 | 5.557e-05 | 6.809e-05 | 8.284e-05 | 8.618e-05 | 9.391e-05 | 7.34e-05 | 8.61e-05 | 8.686e-05 | 8.663e-05 | 8.533e-05 | 8.049e-05 | 7.316e-05 to 8.647e-05 | 10 |

### `decisions-skipped` v1 (decisions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `fan_left` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 7.856 ± 0.5744 | 6.495 ± 0.3217 | 5.227 ± 0.2793 | 6.144 ± 0.5001 | 6.894 ± 0.6494 | 9.681 ± 1.138 | 8.694 ± 0.981 | 12.91 ± 3.216 | 11.15 ± 2.281 | 7.556 ± 0.4306 | 8.261 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 | 2.188 to 3.765 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 7.856 | 6.495 | 5.227 | 6.144 | 6.894 | 9.681 | 8.694 | 12.91 | 11.15 | 7.556 | 8.261 | 6.916 to 9.737 | 10 |

### `device-level-hours` v1, of `fan_right` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 7.856 ± 0.5744 | 6.495 ± 0.3217 | 5.227 ± 0.2793 | 6.144 ± 0.5001 | 6.894 ± 0.6494 | 9.681 ± 1.138 | 8.694 ± 0.981 | 12.91 ± 3.216 | 11.15 ± 2.281 | 7.556 ± 0.4306 | 8.261 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 | 2.188 to 3.765 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 7.856 | 6.495 | 5.227 | 6.144 | 6.894 | 9.681 | 8.694 | 12.91 | 11.15 | 7.556 | 8.261 | 6.916 to 9.737 | 10 |

### `device-level-hours` v1, of `heater` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 6.153 | 7.181 | 7.097 | 7.181 | 6.333 | 5.5 | 5.681 | 4.25 | 4.792 | 6.569 | 6.074 |
| P2 | 5.894 | 7.85 | 7.742 | 7.808 | 6.206 | 5.056 | 5.306 | 3.836 | 4.311 | 7.119 | 6.113 |
| P3 | 7.1 | 9.163 | 9.015 | 9.099 | 7.423 | 6.246 | 6.487 | 4.941 | 5.406 | 8.376 | 7.325 |
| P4 | 6.433 | 8.552 | 8.498 | 8.372 | 6.824 | 5.607 | 5.895 | 4.309 | 4.8 | 7.666 | 6.696 |
| P5 | 6.136 ± 0.3056 | 8.514 ± 0.3165 | 8.359 ± 0.2977 | 8.453 ± 0.3098 | 6.45 ± 0.2991 | 5.11 ± 0.336 | 5.339 ± 0.3303 | 3.522 ± 0.4173 | 4.1 ± 0.3728 | 7.634 ± 0.2666 | 6.362 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -7.1 | -9.163 | -9.015 | -9.099 | -7.423 | -6.246 | -6.487 | -4.941 | -5.406 | -8.376 | -7.325 | -8.228 to -6.402 | 10 |
| P1 | -0.9472 | -1.982 | -1.917 | -1.918 | -1.089 | -0.746 | -0.8064 | -0.691 | -0.6142 | -1.806 | -1.252 | -1.599 to -0.9179 | 10 |
| P2 | -1.206 | -1.313 | -1.273 | -1.29 | -1.217 | -1.19 | -1.181 | -1.105 | -1.095 | -1.256 | -1.213 | -1.255 to -1.168 | 10 |
| P4 | -0.6668 | -0.6115 | -0.5167 | -0.7265 | -0.5992 | -0.6387 | -0.5915 | -0.6324 | -0.6061 | -0.7099 | -0.6299 | -0.6657 to -0.5946 | 10 |
| P5 | -0.9644 | -0.6487 | -0.6553 | -0.6458 | -0.9732 | -1.136 | -1.148 | -1.419 | -1.306 | -0.7416 | -0.9638 | -1.133 to -0.7989 | 10 |

### `device-level-hours` v1, of `roof_vent_1` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 |
| P3 | 1.422 | 1.059 | 0.876 | 0.3525 | 1.265 | 2.448 | 2.264 | 1.988 | 2.958 | 1.263 | 1.59 |
| P4 | 2.253 | 1.698 | 1.412 | 0.695 | 2.024 | 3.731 | 3.461 | 3.337 | 4.484 | 1.995 | 2.509 |
| P5 | 5.218 ± 0.5138 | 4.305 ± 0.4868 | 3.571 ± 0.3566 | 2.816 ± 0.5881 | 4.718 ± 0.4143 | 7.081 ± 0.5839 | 6.525 ± 0.4307 | 7.969 ± 1.556 | 7.947 ± 0.8049 | 4.771 ± 0.5249 | 5.492 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.295 | 0.9794 | 0.8379 | 0.5697 | 1.149 | 1.771 | 1.747 | 2.256 | 2.103 | 1.087 | 1.38 | 1.056 to 1.717 | 10 |
| P4 | 0.8307 | 0.6388 | 0.5356 | 0.3425 | 0.7585 | 1.283 | 1.197 | 1.349 | 1.525 | 0.7322 | 0.9193 | 0.6903 to 1.154 | 10 |
| P5 | 3.796 | 3.246 | 2.695 | 2.463 | 3.453 | 4.632 | 4.261 | 5.981 | 4.988 | 3.509 | 3.902 | 3.29 to 4.562 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

### `device-level-hours` v1, of `roof_vent_2` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 |
| P3 | 1.422 | 1.059 | 0.876 | 0.3525 | 1.265 | 2.448 | 2.264 | 1.988 | 2.958 | 1.263 | 1.59 |
| P4 | 2.253 | 1.698 | 1.412 | 0.695 | 2.024 | 3.731 | 3.461 | 3.337 | 4.484 | 1.995 | 2.509 |
| P5 | 5.218 ± 0.5138 | 4.305 ± 0.4868 | 3.571 ± 0.3566 | 2.816 ± 0.5881 | 4.718 ± 0.4143 | 7.081 ± 0.5839 | 6.525 ± 0.4307 | 7.969 ± 1.556 | 7.947 ± 0.8049 | 4.771 ± 0.5249 | 5.492 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.295 | 0.9794 | 0.8379 | 0.5697 | 1.149 | 1.771 | 1.747 | 2.256 | 2.103 | 1.087 | 1.38 | 1.056 to 1.717 | 10 |
| P4 | 0.8307 | 0.6388 | 0.5356 | 0.3425 | 0.7585 | 1.283 | 1.197 | 1.349 | 1.525 | 0.7322 | 0.9193 | 0.6903 to 1.154 | 10 |
| P5 | 3.796 | 3.246 | 2.695 | 2.463 | 3.453 | 4.632 | 4.261 | 5.981 | 4.988 | 3.509 | 3.902 | 3.29 to 4.562 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

### `device-level-hours` v1, of `roof_vent_3` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 2.717 | 2.039 | 1.714 | 0.9222 | 2.414 | 4.219 | 4.011 | 4.244 | 5.061 | 2.35 | 2.969 |
| P3 | 1.422 | 1.059 | 0.876 | 0.3525 | 1.265 | 2.448 | 2.264 | 1.988 | 2.958 | 1.263 | 1.59 |
| P4 | 2.253 | 1.698 | 1.412 | 0.695 | 2.024 | 3.731 | 3.461 | 3.337 | 4.484 | 1.995 | 2.509 |
| P5 | 5.218 ± 0.5138 | 4.305 ± 0.4868 | 3.571 ± 0.3566 | 2.816 ± 0.5881 | 4.718 ± 0.4143 | 7.081 ± 0.5839 | 6.525 ± 0.4307 | 7.969 ± 1.556 | 7.947 ± 0.8049 | 4.771 ± 0.5249 | 5.492 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.295 | 0.9794 | 0.8379 | 0.5697 | 1.149 | 1.771 | 1.747 | 2.256 | 2.103 | 1.087 | 1.38 | 1.056 to 1.717 | 10 |
| P4 | 0.8307 | 0.6388 | 0.5356 | 0.3425 | 0.7585 | 1.283 | 1.197 | 1.349 | 1.525 | 0.7322 | 0.9193 | 0.6903 to 1.154 | 10 |
| P5 | 3.796 | 3.246 | 2.695 | 2.463 | 3.453 | 4.632 | 4.261 | 5.981 | 4.988 | 3.509 | 3.902 | 3.29 to 4.562 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

### `device-switches` v1, of `fan_left` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 5.111 ± 0.6939 | 2.889 ± 0.7698 | 2.667 ± 0.3333 | 4.778 ± 0.8389 | 4.778 ± 0.5092 | 5 ± 1 | 8 ± 6.96 | 11 ± 4.372 | 7 ± 4.372 | 5.222 ± 0.1925 | 5.644 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 | 72.43 to 85.2 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 5.111 | 2.889 | 2.667 | 4.778 | 4.778 | 5 | 8 | 11 | 7 | 5.222 | 5.644 | 4.289 to 7.244 | 10 |

### `device-switches` v1, of `fan_right` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 5.111 ± 0.6939 | 2.889 ± 0.7698 | 2.667 ± 0.3333 | 4.778 ± 0.8389 | 4.778 ± 0.5092 | 5 ± 1 | 8 ± 6.96 | 11 ± 4.372 | 7 ± 4.372 | 5.222 ± 0.1925 | 5.644 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 | 72.43 to 85.2 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 5.111 | 2.889 | 2.667 | 4.778 | 4.778 | 5 | 8 | 11 | 7 | 5.222 | 5.644 | 4.289 to 7.244 | 10 |

### `device-switches` v1, of `heater` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 147.7 | 151.3 | 159.7 | 150.5 | 147 | 132.2 | 136.2 | 102 | 115.2 | 148.2 | 139 |
| P2 | 323.8 | 345 | 365.3 | 343 | 330 | 285 | 296.5 | 240.3 | 260.8 | 327.7 | 311.8 |
| P3 | 641.7 | 739 | 772.7 | 727.5 | 675.5 | 612.5 | 649.5 | 632.8 | 611.8 | 695 | 675.8 |
| P4 | 610.7 | 715.7 | 785 | 718 | 682.7 | 585.5 | 643 | 594.2 | 580 | 676.3 | 659.1 |
| P5 | 81.17 ± 2.088 | 74.44 ± 10.17 | 84.5 ± 7.858 | 85.17 ± 7.219 | 81.78 ± 7.638 | 75.61 ± 9.044 | 83.39 ± 3.728 | 72.17 ± 9.55 | 78.61 ± 3.203 | 82.61 ± 7.667 | 79.94 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -641.7 | -739 | -772.7 | -727.5 | -675.5 | -612.5 | -649.5 | -632.8 | -611.8 | -695 | -675.8 | -710.3 to -644.3 | 10 |
| P1 | -494 | -587.7 | -613 | -577 | -528.5 | -480.3 | -513.3 | -530.8 | -496.7 | -546.8 | -536.8 | -563.6 to -512.4 | 10 |
| P2 | -317.8 | -394 | -407.3 | -384.5 | -345.5 | -327.5 | -353 | -392.5 | -351 | -367.3 | -364.1 | -381.7 to -346.5 | 10 |
| P4 | -31 | -23.33 | 12.33 | -9.5 | 7.167 | -27 | -6.5 | -38.67 | -31.83 | -18.67 | -16.7 | -26.35 to -6.666 | 10 |
| P5 | -560.5 | -664.6 | -688.2 | -642.3 | -593.7 | -536.9 | -566.1 | -560.7 | -533.2 | -612.4 | -595.9 | -629.2 to -565.2 | 10 |

### `device-switches` v1, of `roof_vent_1` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 |
| P3 | 215.5 | 208.5 | 166.5 | 103.8 | 189.5 | 293.3 | 275.8 | 218 | 280.5 | 218.2 | 217 |
| P4 | 293.7 | 278.5 | 225 | 175.5 | 255.3 | 370.8 | 343.2 | 296.5 | 347.8 | 297.2 | 288.4 |
| P5 | 41.39 ± 4.571 | 44.89 ± 6.73 | 33.61 ± 5.618 | 48.61 ± 4.571 | 32.39 ± 2.213 | 40.39 ± 6.275 | 32.67 ± 6.648 | 50.89 ± 13.35 | 41.39 ± 10.24 | 49.06 ± 9.037 | 41.53 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -136.8 | -116.8 | -92.17 | -48.83 | -117.2 | -203 | -188.5 | -141 | -202.8 | -129.8 | -137.7 | -166.2 to -108.5 | 10 |
| P4 | 78.17 | 70 | 58.5 | 71.67 | 65.83 | 77.5 | 67.33 | 78.5 | 67.33 | 79 | 71.38 | 67.28 to 75.32 | 10 |
| P5 | -174.1 | -163.6 | -132.9 | -55.22 | -157.1 | -252.9 | -243.2 | -167.1 | -239.1 | -169.1 | -175.4 | -208.4 to -139.2 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

### `device-switches` v1, of `roof_vent_2` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 |
| P3 | 215.5 | 208.5 | 166.5 | 103.8 | 189.5 | 293.3 | 275.8 | 218 | 280.5 | 218.2 | 217 |
| P4 | 293.7 | 278.5 | 225 | 175.5 | 255.3 | 370.8 | 343.2 | 296.5 | 347.8 | 297.2 | 288.4 |
| P5 | 41.39 ± 4.571 | 44.89 ± 6.73 | 33.61 ± 5.618 | 48.61 ± 4.571 | 32.39 ± 2.213 | 40.39 ± 6.275 | 32.67 ± 6.648 | 50.89 ± 13.35 | 41.39 ± 10.24 | 49.06 ± 9.037 | 41.53 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -136.8 | -116.8 | -92.17 | -48.83 | -117.2 | -203 | -188.5 | -141 | -202.8 | -129.8 | -137.7 | -166.2 to -108.5 | 10 |
| P4 | 78.17 | 70 | 58.5 | 71.67 | 65.83 | 77.5 | 67.33 | 78.5 | 67.33 | 79 | 71.38 | 67.28 to 75.32 | 10 |
| P5 | -174.1 | -163.6 | -132.9 | -55.22 | -157.1 | -252.9 | -243.2 | -167.1 | -239.1 | -169.1 | -175.4 | -208.4 to -139.2 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

### `device-switches` v1, of `roof_vent_3` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78.67 | 91.67 | 74.33 | 55 | 72.33 | 90.33 | 87.33 | 77 | 77.67 | 88.33 | 79.27 |
| P3 | 215.5 | 208.5 | 166.5 | 103.8 | 189.5 | 293.3 | 275.8 | 218 | 280.5 | 218.2 | 217 |
| P4 | 293.7 | 278.5 | 225 | 175.5 | 255.3 | 370.8 | 343.2 | 296.5 | 347.8 | 297.2 | 288.4 |
| P5 | 41.39 ± 4.571 | 44.89 ± 6.73 | 33.61 ± 5.618 | 48.61 ± 4.571 | 32.39 ± 2.213 | 40.39 ± 6.275 | 32.67 ± 6.648 | 50.89 ± 13.35 | 41.39 ± 10.24 | 49.06 ± 9.037 | 41.53 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -136.8 | -116.8 | -92.17 | -48.83 | -117.2 | -203 | -188.5 | -141 | -202.8 | -129.8 | -137.7 | -166.2 to -108.5 | 10 |
| P4 | 78.17 | 70 | 58.5 | 71.67 | 65.83 | 77.5 | 67.33 | 78.5 | 67.33 | 79 | 71.38 | 67.28 to 75.32 | 10 |
| P5 | -174.1 | -163.6 | -132.9 | -55.22 | -157.1 | -252.9 | -243.2 | -167.1 | -239.1 | -169.1 | -175.4 | -208.4 to -139.2 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

### `heat-given` v1 (MJ m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 34.61 | 40.39 | 39.92 | 40.39 | 35.62 | 30.94 | 31.95 | 23.91 | 26.95 | 36.95 | 34.16 |
| P2 | 33.16 | 44.16 | 43.55 | 43.92 | 34.91 | 28.44 | 29.84 | 21.58 | 24.25 | 40.05 | 34.38 |
| P3 | 39.94 | 51.54 | 50.71 | 51.18 | 41.75 | 35.13 | 36.49 | 27.79 | 30.41 | 47.11 | 41.21 |
| P4 | 36.19 | 48.1 | 47.8 | 47.09 | 38.38 | 31.54 | 33.16 | 24.24 | 27 | 43.12 | 37.66 |
| P5 | 34.51 ± 1.719 | 47.89 ± 1.78 | 47.02 ± 1.674 | 47.55 ± 1.742 | 36.28 ± 1.682 | 28.74 ± 1.89 | 30.03 ± 1.858 | 19.81 ± 2.348 | 23.06 ± 2.097 | 42.94 ± 1.5 | 35.78 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -39.94 | -51.54 | -50.71 | -51.18 | -41.75 | -35.13 | -36.49 | -27.79 | -30.41 | -47.11 | -41.21 | -46.28 to -36.01 | 10 |
| P1 | -5.328 | -11.15 | -10.79 | -10.79 | -6.128 | -4.196 | -4.536 | -3.887 | -3.455 | -10.16 | -7.042 | -8.995 to -5.163 | 10 |
| P2 | -6.781 | -7.386 | -7.16 | -7.258 | -6.847 | -6.696 | -6.645 | -6.215 | -6.158 | -7.067 | -6.821 | -7.058 to -6.569 | 10 |
| P4 | -3.751 | -3.44 | -2.906 | -4.087 | -3.37 | -3.593 | -3.327 | -3.557 | -3.409 | -3.993 | -3.543 | -3.744 to -3.344 | 10 |
| P5 | -5.424 | -3.649 | -3.686 | -3.633 | -5.474 | -6.389 | -6.458 | -7.983 | -7.345 | -4.171 | -5.421 | -6.374 to -4.494 | 10 |

### `hours-humidity-above-limit` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 15.08 | 15.12 | 18.22 | 15.4 | 18.52 | 18.5 | 16.28 | 16.4 | 17.1 | 17.03 | 16.77 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 15.08 | 15.12 | 18.22 | 15.4 | 18.52 | 18.5 | 16.28 | 16.4 | 17.1 | 17.03 | 16.77 | 15.99 to 17.56 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `hours-temperature-outside-band-by-day` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 43.15 | 48.75 | 46.58 | 36.08 | 42.73 | 47.83 | 48.73 | 38.8 | 47.17 | 44.72 | 44.45 |
| P1 | 37.72 | 42.38 | 39.35 | 29.8 | 36.57 | 43.2 | 43.32 | 34.23 | 43.13 | 39.55 | 38.92 |
| P2 | 3.717 | 5.233 | 5.15 | 3.333 | 4.3 | 7.3 | 6.3 | 7.117 | 10.3 | 4.667 | 5.742 |
| P3 | 19.08 | 17.45 | 14.63 | 5.567 | 19.13 | 29.02 | 28.17 | 22.72 | 30.52 | 18.38 | 20.47 |
| P4 | 10.23 | 8.883 | 9.117 | 7.533 | 9.917 | 14.47 | 13.05 | 13.45 | 18.45 | 9.233 | 11.43 |
| P5 | 0.3278 ± 0.02546 | 0.2056 ± 0.009623 | 0.2056 ± 0.02546 | 0.2111 ± 0.01925 | 0.1778 ± 0.02546 | 3.967 ± 0.07638 | 2.856 ± 0.03469 | 6.672 ± 1.079 | 8.456 ± 0.1988 | 0.3056 ± 0.009623 | 2.338 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 24.07 | 31.3 | 31.95 | 30.52 | 23.6 | 18.82 | 20.57 | 16.08 | 16.65 | 26.33 | 23.99 | 20.51 to 27.59 | 10 |
| P1 | 18.63 | 24.93 | 24.72 | 24.23 | 17.43 | 14.18 | 15.15 | 11.52 | 12.62 | 21.17 | 18.46 | 15.47 to 21.52 | 10 |
| P2 | -15.37 | -12.22 | -9.483 | -2.233 | -14.83 | -21.72 | -21.87 | -15.6 | -20.22 | -13.72 | -14.72 | -18.01 to -11.02 | 10 |
| P4 | -8.85 | -8.567 | -5.517 | 1.967 | -9.217 | -14.55 | -15.12 | -9.267 | -12.07 | -9.15 | -9.033 | -11.6 to -5.985 | 10 |
| P5 | -18.76 | -17.24 | -14.43 | -5.356 | -18.96 | -25.05 | -25.31 | -16.04 | -22.06 | -18.08 | -18.13 | -21.22 to -14.52 | 10 |

### `hours-temperature-outside-band-by-night` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 68.32 | 69.72 | 70.05 | 70.55 | 68.53 | 66.97 | 67.38 | 61.37 | 65.82 | 69.67 | 67.84 |
| P1 | 27.73 | 32.53 | 32.45 | 31.3 | 30.42 | 28.52 | 29.2 | 29.52 | 30.57 | 32.72 | 30.49 |
| P2 | 13.22 | 16.87 | 15.72 | 17.1 | 12.53 | 10.95 | 10.55 | 7.233 | 8.2 | 15.4 | 12.78 |
| P3 | 4.467 | 2.5 | 2.7 | 2.85 | 5.883 | 6.683 | 7 | 8.75 | 8.417 | 3.35 | 5.26 |
| P4 | 0.2 | 0.2167 | 0.2667 | 0.1833 | 0.5 | 0.7833 | 0.6833 | 1.533 | 1.733 | 0.4167 | 0.6517 |
| P5 | 0.01667 ± 0 | 0.01111 ± 0.01925 | 0.01111 ± 0.01925 | 0.005556 ± 0.009623 | 0.02222 ± 0.009623 | 0.08889 ± 0.01925 | 0.08333 ± 0 | 0.5722 ± 0.2117 | 0.2167 ± 0.01667 | 0.02222 ± 0.009623 | 0.105 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 63.85 | 67.22 | 67.35 | 67.7 | 62.65 | 60.28 | 60.38 | 52.62 | 57.4 | 66.32 | 62.58 | 59.52 to 65.32 | 10 |
| P1 | 23.27 | 30.03 | 29.75 | 28.45 | 24.53 | 21.83 | 22.2 | 20.77 | 22.15 | 29.37 | 25.23 | 23.1 to 27.45 | 10 |
| P2 | 8.75 | 14.37 | 13.02 | 14.25 | 6.65 | 4.267 | 3.55 | -1.517 | -0.2167 | 12.05 | 7.517 | 3.998 to 10.92 | 10 |
| P4 | -4.267 | -2.283 | -2.433 | -2.667 | -5.383 | -5.9 | -6.317 | -7.217 | -6.683 | -2.933 | -4.608 | -5.735 to -3.483 | 10 |
| P5 | -4.45 | -2.489 | -2.689 | -2.844 | -5.861 | -6.594 | -6.917 | -8.178 | -8.2 | -3.328 | -5.155 | -6.514 to -3.826 | 10 |

### `humidity-above-limit` v1 (%·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 27.54 | 35.94 | 31.79 | 18.34 | 35.69 | 33.31 | 25.58 | 32.58 | 26.1 | 34.45 | 30.13 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 27.54 | 35.94 | 31.79 | 18.34 | 35.69 | 33.31 | 25.58 | 32.58 | 26.1 | 34.45 | 30.13 | 26.62 to 33.18 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `priced-score` v1 (currency m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 18.81 | 24.92 | 23.81 | 23.12 | 19.25 | 17.98 | 18.3 | 11.96 | 15.83 | 23.06 | 19.7 |
| P1 | 5.14 | 6.001 | 5.506 | 4.269 | 5.203 | 6.823 | 6.732 | 5.435 | 7.529 | 6.053 | 5.869 |
| P2 | 1.129 | 1.633 | 1.536 | 1.585 | 1.175 | 1.03 | 1.029 | 0.7715 | 0.9983 | 1.436 | 1.232 |
| P3 | 1.376 | 1.529 | 1.492 | 1.367 | 1.396 | 1.582 | 1.545 | 1.33 | 1.706 | 1.487 | 1.481 |
| P4 | 1.086 | 1.397 | 1.403 | 1.377 | 1.135 | 1.063 | 1.063 | 0.8949 | 1.129 | 1.272 | 1.182 |
| P5 | 0.8714 ± 0.04151 | 1.206 ± 0.04422 | 1.184 ± 0.04231 | 1.199 ± 0.04318 | 0.9149 ± 0.04101 | 0.8083 ± 0.04593 | 0.8114 ± 0.04496 | 0.6315 ± 0.0529 | 0.8468 ± 0.0507 | 1.083 ± 0.03772 | 0.9555 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 17.43 | 23.4 | 22.32 | 21.75 | 17.85 | 16.4 | 16.75 | 10.63 | 14.12 | 21.57 | 18.22 | 15.82 to 20.53 | 10 |
| P1 | 3.765 | 4.473 | 4.014 | 2.902 | 3.807 | 5.241 | 5.187 | 4.105 | 5.823 | 4.566 | 4.388 | 3.886 to 4.894 | 10 |
| P2 | -0.2469 | 0.1039 | 0.04422 | 0.2186 | -0.2204 | -0.5523 | -0.5159 | -0.5587 | -0.7073 | -0.05162 | -0.2486 | -0.4383 to -0.05646 | 10 |
| P4 | -0.2899 | -0.1319 | -0.0889 | 0.01071 | -0.2606 | -0.5197 | -0.4816 | -0.4353 | -0.577 | -0.2154 | -0.299 | -0.4147 to -0.1815 | 10 |
| P5 | -0.5042 | -0.323 | -0.3084 | -0.1681 | -0.4807 | -0.7739 | -0.7333 | -0.6988 | -0.8588 | -0.4048 | -0.5254 | -0.6602 to -0.3897 | 10 |

### `temperature-outside-band-by-day` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 176.3 | 208.2 | 201.4 | 147.1 | 182.2 | 218.7 | 220.5 | 158.1 | 231.2 | 190.9 | 193.5 |
| P1 | 108.9 | 104.3 | 94.11 | 48.32 | 103.5 | 166.8 | 159.5 | 116.2 | 188.3 | 110.5 | 120 |
| P2 | 2 | 3.428 | 3.183 | 2.411 | 2.331 | 4.539 | 3.527 | 4.624 | 9.581 | 2.61 | 3.823 |
| P3 | 10.29 | 6.54 | 5.915 | 1.363 | 9.459 | 20.22 | 18.06 | 16.7 | 26.87 | 8.47 | 12.39 |
| P4 | 5.907 | 6.313 | 6.762 | 6.496 | 5.667 | 8.78 | 7.542 | 8.813 | 14.28 | 6.273 | 7.684 |
| P5 | 0.1879 ± 0.05361 | 0.1457 ± 0.03306 | 0.1449 ± 0.01761 | 0.2012 ± 0.02215 | 0.1591 ± 0.04274 | 2.875 ± 0.05997 | 1.907 ± 0.06471 | 4.227 ± 0.2578 | 8.832 ± 0.08814 | 0.1765 ± 0.006216 | 1.886 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 166 | 201.7 | 195.5 | 145.8 | 172.7 | 198.4 | 202.4 | 141.4 | 204.3 | 182.4 | 181.1 | 166.4 to 194 | 10 |
| P1 | 98.58 | 97.8 | 88.2 | 46.96 | 94 | 146.6 | 141.4 | 99.47 | 161.4 | 102.1 | 107.6 | 87.77 to 127.3 | 10 |
| P2 | -8.293 | -3.112 | -2.732 | 1.047 | -7.128 | -15.68 | -14.54 | -12.08 | -17.29 | -5.86 | -8.567 | -12.12 to -4.937 | 10 |
| P4 | -4.386 | -0.2268 | 0.8463 | 5.132 | -3.792 | -11.44 | -10.52 | -7.886 | -12.59 | -2.197 | -4.706 | -8.06 to -1.221 | 10 |
| P5 | -10.11 | -6.394 | -5.77 | -1.162 | -9.3 | -17.35 | -16.16 | -12.47 | -18.04 | -8.294 | -10.5 | -13.67 to -7.252 | 10 |

### `temperature-outside-band-by-night` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 446 | 616.6 | 587 | 620.3 | 453.5 | 375.2 | 385.2 | 235.3 | 292 | 572.1 | 458.3 |
| P1 | 33.54 | 61.94 | 56.05 | 60.2 | 40.18 | 34.75 | 38.22 | 45 | 40.18 | 60.34 | 47.04 |
| P2 | 7.905 | 14.08 | 11.62 | 13.71 | 7.662 | 6.02 | 5.818 | 3.052 | 3.422 | 11.77 | 8.506 |
| P3 | 2.172 | 1.328 | 1.429 | 1.404 | 2.158 | 3.148 | 2.921 | 4.406 | 4.559 | 1.724 | 2.525 |
| P4 | 0.0301 | 0.03503 | 0.04943 | 0.04531 | 0.07947 | 0.2715 | 0.1702 | 0.7561 | 0.7648 | 0.07985 | 0.2282 |
| P5 | 0.007314 ± 9.233e-05 | 0.005797 ± 0.01004 | 0.001975 ± 0.00342 | 0.001075 ± 0.001862 | 0.009858 ± 0.002437 | 0.03765 ± 0.01749 | 0.03322 ± 0.01099 | 0.2599 ± 0.03389 | 0.1151 ± 0.03938 | 0.01256 ± 0.005907 | 0.04844 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 443.8 | 615.3 | 585.6 | 618.9 | 451.3 | 372.1 | 382.3 | 230.8 | 287.4 | 570.4 | 455.8 | 373.9 to 535.6 | 10 |
| P1 | 31.37 | 60.61 | 54.62 | 58.8 | 38.02 | 31.6 | 35.3 | 40.6 | 35.62 | 58.62 | 44.52 | 37.57 to 51.83 | 10 |
| P2 | 5.733 | 12.75 | 10.19 | 12.31 | 5.504 | 2.872 | 2.897 | -1.354 | -1.137 | 10.05 | 5.981 | 2.893 to 9.02 | 10 |
| P4 | -2.142 | -1.293 | -1.38 | -1.359 | -2.079 | -2.876 | -2.751 | -3.65 | -3.794 | -1.644 | -2.297 | -2.87 to -1.772 | 10 |
| P5 | -2.165 | -1.322 | -1.427 | -1.403 | -2.148 | -3.11 | -2.888 | -4.146 | -4.444 | -1.712 | -2.477 | -3.189 to -1.847 | 10 |

## Feasibility

An episode meets a constraint when how far outside its bounds it went, integrated, is within the benchmark's tolerance. Each episode that does not is named here, and kept in every other table.

### `air-temperature-by-day`: `temperature-outside-band-by-day` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 9 | 1 | 0 |
| P3 | 2 | 8 | 0 |
| P4 | 2 | 8 | 0 |
| P5 | 27 | 3 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 176.3 K·h
- P0: episode 5 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 208.2 K·h
- P0: episode 10 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 201.4 K·h
- P0: episode 15 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 147.1 K·h
- P0: episode 20 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 182.2 K·h
- P0: episode 25 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 218.7 K·h
- P0: episode 30 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 220.5 K·h
- P0: episode 35 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 158.1 K·h
- P0: episode 40 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 231.2 K·h
- P0: episode 45 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 190.9 K·h
- P1: episode 1 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 108.9 K·h
- P1: episode 6 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 104.3 K·h
- P1: episode 11 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 94.11 K·h
- P1: episode 16 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 48.32 K·h
- P1: episode 21 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 103.5 K·h
- P1: episode 26 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 166.8 K·h
- P1: episode 31 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 159.5 K·h
- P1: episode 36 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 116.2 K·h
- P1: episode 41 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 188.3 K·h
- P1: episode 46 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 110.5 K·h
- P2: episode 42 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 9.581 K·h
- P3: episode 3 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 10.29 K·h
- P3: episode 8 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 6.54 K·h
- P3: episode 23 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 9.459 K·h
- P3: episode 28 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 20.22 K·h
- P3: episode 33 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 18.06 K·h
- P3: episode 38 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 16.7 K·h
- P3: episode 43 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 26.87 K·h
- P3: episode 48 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 8.47 K·h
- P4: episode 9 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 6.313 K·h
- P4: episode 14 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 6.762 K·h
- P4: episode 19 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 6.496 K·h
- P4: episode 29 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 8.78 K·h
- P4: episode 34 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 7.542 K·h
- P4: episode 39 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 8.813 K·h
- P4: episode 44 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 14.28 K·h
- P4: episode 49 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 6.273 K·h
- P5: episode 24 of `learning_held_out_minus_0_5` (condition 8, seed 0), 8.889 K·h
- P5: episode 25 of `learning_held_out_minus_0_5` (condition 8, seed 1), 8.876 K·h
- P5: episode 26 of `learning_held_out_minus_0_5` (condition 8, seed 2), 8.731 K·h

### `air-temperature-by-night`: `temperature-outside-band-by-night` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 3 | 7 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |
| P5 | 30 | 0 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 446 K·h
- P0: episode 5 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 616.6 K·h
- P0: episode 10 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 587 K·h
- P0: episode 15 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 620.3 K·h
- P0: episode 20 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 453.5 K·h
- P0: episode 25 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 375.2 K·h
- P0: episode 30 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 385.2 K·h
- P0: episode 35 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 235.3 K·h
- P0: episode 40 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 292 K·h
- P0: episode 45 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 572.1 K·h
- P1: episode 1 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 33.54 K·h
- P1: episode 6 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 61.94 K·h
- P1: episode 11 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 56.05 K·h
- P1: episode 16 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 60.2 K·h
- P1: episode 21 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 40.18 K·h
- P1: episode 26 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 34.75 K·h
- P1: episode 31 of `air_bias_held_out_minus_0_5` (condition 6, seed none), 38.22 K·h
- P1: episode 36 of `air_bias_held_out_minus_0_5` (condition 7, seed none), 45 K·h
- P1: episode 41 of `air_bias_held_out_minus_0_5` (condition 8, seed none), 40.18 K·h
- P1: episode 46 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 60.34 K·h
- P2: episode 2 of `air_bias_held_out_minus_0_5` (condition 0, seed none), 7.905 K·h
- P2: episode 7 of `air_bias_held_out_minus_0_5` (condition 1, seed none), 14.08 K·h
- P2: episode 12 of `air_bias_held_out_minus_0_5` (condition 2, seed none), 11.62 K·h
- P2: episode 17 of `air_bias_held_out_minus_0_5` (condition 3, seed none), 13.71 K·h
- P2: episode 22 of `air_bias_held_out_minus_0_5` (condition 4, seed none), 7.662 K·h
- P2: episode 27 of `air_bias_held_out_minus_0_5` (condition 5, seed none), 6.02 K·h
- P2: episode 47 of `air_bias_held_out_minus_0_5` (condition 9, seed none), 11.77 K·h

### `air-humidity`: `humidity-above-limit` v1 within 36 %·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 10 | 0 | 0 |
| P1 | 10 | 0 | 0 |
| P2 | 10 | 0 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |
| P5 | 30 | 0 | 0 |

## Trade-off: heat given against hours outside the band

Each policy's `heat-given` v1 against its hours outside the band, `hours-temperature-outside-band-by-day` v1 and `hours-temperature-outside-band-by-night` v1 summed, each a mean over the conditions. On the front: no other matched policy has as little of both and less of one.

| Policy | Heat given | Hours outside | On the front |
| --- | --- | --- | --- |
| P0 | 0 | 112.3 | yes |
| P1 | 34.16 | 69.42 | yes |
| P2 | 34.38 | 18.52 | yes |
| P3 | 41.21 | 25.73 | no |
| P4 | 37.66 | 12.09 | no |
| P5 | 35.78 | 2.443 | yes |

## Priced ranking

### `priced-score` v1 (currency m⁻²)

Worked out again from the measures it weighs, at the benchmark's prices, its penalty prices (`temperature-by-day-penalty`, `temperature-by-night-penalty`, `humidity-penalty`) at half, as stated and double, and its other prices as stated; each a mean over the conditions, ranked the least first. Its penalties are a convention the benchmark states, not a loss a greenhouse measured; it is shown beside the measures it weighs, never in their place.

| Policy | ×0.5 | ×0.5 rank | ×1 | ×1 rank | ×2 | ×2 rank |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | 9.852 | 6 | 19.7 | 6 | 39.41 | 6 |
| P1 | 3.363 | 5 | 5.869 | 5 | 10.88 | 5 |
| P2 | 1.047 | 2 | 1.232 | 3 | 1.602 | 3 |
| P3 | 1.257 | 4 | 1.481 | 4 | 1.928 | 4 |
| P4 | 1.063 | 3 | 1.182 | 2 | 1.419 | 2 |
| P5 | 0.9265 | 1 | 0.9555 | 1 | 1.014 | 1 |

The ranking turns on the penalty prices:

- ×0.5: P2 ranks 2, 3 at the stated prices
- ×0.5: P4 ranks 3, 2 at the stated prices

| Price | Value | Unit | A convention | Source | Date |
| --- | --- | --- | --- | --- | --- |
| `heat` | 0.02508 | EUR MJ⁻¹ | no | Eurostat, Gas prices for non-household consumers - bi-annual data (from 2007 onwards), nrg_pc_203: the Netherlands, consumption from 10 000 to 99 999 GJ (band I3), excluding VAT and other recoverable taxes and levies, the first half of 2026 | 2026-10-19 |
| `temperature-by-day-penalty` | 0.03 | EUR m⁻² (K·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |
| `temperature-by-night-penalty` | 0.03 | EUR m⁻² (K·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |
| `humidity-penalty` | 0.005 | EUR m⁻² (%·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |

## Predictions, never compared

What the benchmark reports alone, such as the crop model's harvest: shown for each policy, never compared, ranked or priced.

### `harvest` v1 (g m⁻²): the crop model's prediction

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 ± 0 | 0 |

## References

None was read.

## Records

| Experiment | Episode | Policy | Condition | Seed | Record SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `air_bias_held_out_minus_0_5` | 0 | P0 | 0 | none | `46a602955874739ddb9d121e29cf9a68009671f1b8aa8032527e85f72c9f32e1` |
| `air_bias_held_out_minus_0_5` | 1 | P1 | 0 | none | `74636759f52836ad5e849b8da10b976bd95c365d31991bc39a0eb8fe63327eb4` |
| `air_bias_held_out_minus_0_5` | 2 | P2 | 0 | none | `984e6ae09c3d325d30115afa2de3ecedcd62f887a64ccd3e2a947b92f5b43da7` |
| `air_bias_held_out_minus_0_5` | 3 | P3 | 0 | none | `18615d2f64a5957f054ab4401531000fd97c90722e42af6b5e3239af84405964` |
| `air_bias_held_out_minus_0_5` | 4 | P4 | 0 | none | `a56e534eaa25603df727973eae47966a90b7b36521737628da50d4392a2c3a92` |
| `air_bias_held_out_minus_0_5` | 5 | P0 | 1 | none | `25384a5ac83508726949970973615bd901c9cd5fe5825d86fba43ae4e5c24bd3` |
| `air_bias_held_out_minus_0_5` | 6 | P1 | 1 | none | `72407bc429140fa27190e42d9f3cbdf82fee6d690bfa9b4ff1d91b337a8849a4` |
| `air_bias_held_out_minus_0_5` | 7 | P2 | 1 | none | `aa25298821fcd6d0df9a6ae995219423cab21e0b011eb59e6bc53b990d8d89b9` |
| `air_bias_held_out_minus_0_5` | 8 | P3 | 1 | none | `d7c5a70211e13dcafd94d7f6abafe76ac0d1e508792dd2c83f1a138f2dd11bc0` |
| `air_bias_held_out_minus_0_5` | 9 | P4 | 1 | none | `44288c37825be515c9c6a37a94bf045bff82e085b2dec02d68b272e0ea3108a4` |
| `air_bias_held_out_minus_0_5` | 10 | P0 | 2 | none | `59935a4b05419d9e7dd7cfce3111a8844c8223f5f29b9ccf57e18a866014a914` |
| `air_bias_held_out_minus_0_5` | 11 | P1 | 2 | none | `44cc1df9e56118a11f212aab45d890f32c48d48249d904b33db5fedb34c630ec` |
| `air_bias_held_out_minus_0_5` | 12 | P2 | 2 | none | `f029f5f757c403ecf22a6b4e523bfde03db3d1d226eea1d8541b89591152cacd` |
| `air_bias_held_out_minus_0_5` | 13 | P3 | 2 | none | `d886fa74e2d7ff503fe9f8c95ae52ed016d13000f57c5794cbf65f9d5f347c2a` |
| `air_bias_held_out_minus_0_5` | 14 | P4 | 2 | none | `3e47d2d10c081f1ef46e0e66302fa65eb9a21422ae4f28c42c80f1d93d8313a4` |
| `air_bias_held_out_minus_0_5` | 15 | P0 | 3 | none | `990f5de47d295a5c47fffbfc8fbc148919641537eb027a5689256052857b6f44` |
| `air_bias_held_out_minus_0_5` | 16 | P1 | 3 | none | `2b64e082415a729dbec06d9960d225d48b830275b0c6a9087f4029bcb4d28b80` |
| `air_bias_held_out_minus_0_5` | 17 | P2 | 3 | none | `4e4fc32f9e121f8e5520184b362077068ec9484d11b0124482c8ba16607004cd` |
| `air_bias_held_out_minus_0_5` | 18 | P3 | 3 | none | `0bbb22a518f3b6d5171a83723b4a2b5b3460624077b2125a95778f567b81da29` |
| `air_bias_held_out_minus_0_5` | 19 | P4 | 3 | none | `fe9ee36446e168cb6e8b325d8e1d24babd25d58039a90ede0f2ea0eb72893b41` |
| `air_bias_held_out_minus_0_5` | 20 | P0 | 4 | none | `c500060e1d3d92fc9b44c536b58f8dde961408a0fc742982fdac5929ab40a7d1` |
| `air_bias_held_out_minus_0_5` | 21 | P1 | 4 | none | `98b48d44e924b4fbb8a60b07495402717947bb30db771cb081bba08faf0c2e2e` |
| `air_bias_held_out_minus_0_5` | 22 | P2 | 4 | none | `59e74a11902ef9a95d30e508cfd39ddf716d87affdca06c6d657baf200bcc745` |
| `air_bias_held_out_minus_0_5` | 23 | P3 | 4 | none | `bc5fa5389f511eff0243473c6095af07bd93184658761d1b2c912b20d3b2449b` |
| `air_bias_held_out_minus_0_5` | 24 | P4 | 4 | none | `55e7583e0e711e8d32e003fc03b84e8fbe69e67991cbc623143a6fc80a91ecb9` |
| `air_bias_held_out_minus_0_5` | 25 | P0 | 5 | none | `48821a9adfe53ae868b290e4ddd610b691a89a5ee19dfb14858557435ced7ff6` |
| `air_bias_held_out_minus_0_5` | 26 | P1 | 5 | none | `fe80922788068252c3aa679c0224d46740a087853db07d59c083bed769436cc2` |
| `air_bias_held_out_minus_0_5` | 27 | P2 | 5 | none | `99387465e1c6ea5a28eb12536c0fc8392ac207ee2c8c5f70edbd868f4ad1150b` |
| `air_bias_held_out_minus_0_5` | 28 | P3 | 5 | none | `c18d48ceb69b589956afa6b504a04544238da115a580af3b4728899590cb6bfa` |
| `air_bias_held_out_minus_0_5` | 29 | P4 | 5 | none | `f51459f69f7b5808a7400d267dd6e065d3c4adfe713edf143715de965e746aef` |
| `air_bias_held_out_minus_0_5` | 30 | P0 | 6 | none | `d5ba6090f9233a68da1a9c42f30f6edc68ce2a90ec2e44b25fb6d4165cb2a661` |
| `air_bias_held_out_minus_0_5` | 31 | P1 | 6 | none | `5a6b9c768e9b3e3981861a9c5895349cca9cb29dd591f27580e8d671bc0ff5da` |
| `air_bias_held_out_minus_0_5` | 32 | P2 | 6 | none | `ec7766410ed97e3ea7b75f690df55bd0de819f3aadd7f5a0ba4d12c5f1eb90d9` |
| `air_bias_held_out_minus_0_5` | 33 | P3 | 6 | none | `b2f15f3a318ad71f5f1ea2c2b5253c0567c929fe393def79433ed73acf35404b` |
| `air_bias_held_out_minus_0_5` | 34 | P4 | 6 | none | `254b625148f2c0535876964647e0a69eb9dcfb322a4f2df5d4088dcab5af9e32` |
| `air_bias_held_out_minus_0_5` | 35 | P0 | 7 | none | `5afafe769311cc3fad54906ff96bcd99bb99ab0666a345f0bb7dcb88d9dd9ead` |
| `air_bias_held_out_minus_0_5` | 36 | P1 | 7 | none | `08f554f9098c36c41fe514b2aadbe6537ce0e1c864d1f9b9b2068591eded0c9a` |
| `air_bias_held_out_minus_0_5` | 37 | P2 | 7 | none | `af19347ac392b5ffbeec432c6fde985fc74a090b06f8db6c2ae06b904a79c7ac` |
| `air_bias_held_out_minus_0_5` | 38 | P3 | 7 | none | `21e63355741ce146f26e35d19076f776f3fc66dc27102132967e20d78fe29859` |
| `air_bias_held_out_minus_0_5` | 39 | P4 | 7 | none | `7459d4569b12decb16206ef0847e803da68f36b3b28859ce8c54b6e9411509ad` |
| `air_bias_held_out_minus_0_5` | 40 | P0 | 8 | none | `2766e1c7fb739ade43040a3fab8986cff66c5cbd5ee8e52c4904aa67414d10c7` |
| `air_bias_held_out_minus_0_5` | 41 | P1 | 8 | none | `0f8d245412e5a018ed366cad591b69f4b04a8bbf7c2308f95fba16772c16695b` |
| `air_bias_held_out_minus_0_5` | 42 | P2 | 8 | none | `0664db710ff21ae6981bfc51de037b7cc9099551d0b720b1ef76c9ef5021254d` |
| `air_bias_held_out_minus_0_5` | 43 | P3 | 8 | none | `e2adfc8b6834890356f9bd3e777a9bbbdb7d2662cf35ae66c4b75d729c467fd7` |
| `air_bias_held_out_minus_0_5` | 44 | P4 | 8 | none | `8f60eed1d2b31ccc662128a1f2cc338e6936bcea499a6d0b646ec45968754f31` |
| `air_bias_held_out_minus_0_5` | 45 | P0 | 9 | none | `f04d003c63f08024963b2e394161963a0c16253b2638479434d5222bd4973496` |
| `air_bias_held_out_minus_0_5` | 46 | P1 | 9 | none | `da377c481bf650c58e132a08e72a19d2aa4fc1eee2c762d4b06bb982e32671cd` |
| `air_bias_held_out_minus_0_5` | 47 | P2 | 9 | none | `68dec88a29dfea7510bd16411bc6aeae201ef00f59185e2a05839290eed3fe5d` |
| `air_bias_held_out_minus_0_5` | 48 | P3 | 9 | none | `62848decbe94da5bd0f15642cd8ae30a4447e6b4a9b9b1c902e83fc325a212e5` |
| `air_bias_held_out_minus_0_5` | 49 | P4 | 9 | none | `77518f1b8770c62fa5d6e620f7f9f16197f5aec7836c40d2c5056d016174fd74` |
| `learning_held_out_minus_0_5` | 0 | P5 | 0 | 0 | `dda2e14c0b9844e0929865d41f2e90174a34c40a37b7e473785f6238b6a616c9` |
| `learning_held_out_minus_0_5` | 1 | P5 | 0 | 1 | `5384a68395bf531e5d0b8816bc1be395d81987c1764ffa78a1e587a57719532c` |
| `learning_held_out_minus_0_5` | 2 | P5 | 0 | 2 | `481131be3fca987cb443381aabc973037e88b3a7552a5d2b013252bd022b27d0` |
| `learning_held_out_minus_0_5` | 3 | P5 | 1 | 0 | `2e31548553356785337944ee23072b7361eb3c0fd0c61c5aedcc9edee60e4535` |
| `learning_held_out_minus_0_5` | 4 | P5 | 1 | 1 | `dd56b015bcafe396000af4e127b2acfaf90dcb1ac84e97cc7c7e4cde08bae5a1` |
| `learning_held_out_minus_0_5` | 5 | P5 | 1 | 2 | `93700742574f6bde0a33b8972ba5f5e1788fcb7b60abe586fa6ec2609df89845` |
| `learning_held_out_minus_0_5` | 6 | P5 | 2 | 0 | `5f1eebd1a2b7dab31fc32ca7675776fefb030fa316150b503132b4ac7e132b3a` |
| `learning_held_out_minus_0_5` | 7 | P5 | 2 | 1 | `199bef00f0f4ea1e6d42491c815d01942bb3f828805ac1981504a0b44465c960` |
| `learning_held_out_minus_0_5` | 8 | P5 | 2 | 2 | `5f06f84df0bf56cc96f83a5917259369c7fe9ae38501e648026c603661f70b7a` |
| `learning_held_out_minus_0_5` | 9 | P5 | 3 | 0 | `54cc980f67f338ea9a46b03febecf7f978578cfe11aca3493c86b9fd99776bec` |
| `learning_held_out_minus_0_5` | 10 | P5 | 3 | 1 | `c967856427a914f1a1e249edbc76f8f00ea13a8e919a0c5f3ad7679da230f6a1` |
| `learning_held_out_minus_0_5` | 11 | P5 | 3 | 2 | `3d3dc12a42e5ede28d59a23dd696dcf1122f288e738eeb9e91f64e5f8c372809` |
| `learning_held_out_minus_0_5` | 12 | P5 | 4 | 0 | `0bbb9a9f966d16b3928397842f223c123aa4196745c9b8bfda7a2e986155b15c` |
| `learning_held_out_minus_0_5` | 13 | P5 | 4 | 1 | `688b4e8685663740b8948722d2b78b755cb13fbf57116b909b737eab97c063d9` |
| `learning_held_out_minus_0_5` | 14 | P5 | 4 | 2 | `9b1ed2e0b9298f90d493e5194622ff2772a9a53bd14cf6ca3fb03c7590d43ed5` |
| `learning_held_out_minus_0_5` | 15 | P5 | 5 | 0 | `de005ac40b60caa64ff71ad4a6bd6b50587e81ef3061867157cc660a1a19e233` |
| `learning_held_out_minus_0_5` | 16 | P5 | 5 | 1 | `1d4227d1993ec99e3020a47e8ba8a8bbba9e6520333cbf188cd551f5eb797f06` |
| `learning_held_out_minus_0_5` | 17 | P5 | 5 | 2 | `e31eb17a8a3985450d7768f9f42d74e66698af58862e5d43c54d65d38dc2f09a` |
| `learning_held_out_minus_0_5` | 18 | P5 | 6 | 0 | `4a1a921266e20b6a613afad4daac2ea162791e1e765b2ee256c00434703e73ae` |
| `learning_held_out_minus_0_5` | 19 | P5 | 6 | 1 | `01804b144c2088bff4105d3ac09a65f644dc0b20d6936429ebbec35adac1f4a8` |
| `learning_held_out_minus_0_5` | 20 | P5 | 6 | 2 | `3921d74b3d2accecf1cbc3ddad9c18176638317dbab9f97c4edc0ba722e991fb` |
| `learning_held_out_minus_0_5` | 21 | P5 | 7 | 0 | `cf2eb2304d515e2f1ab8047ba3a8093a2aa568eb4e2bacca995cc6a884cfb6b7` |
| `learning_held_out_minus_0_5` | 22 | P5 | 7 | 1 | `226792db62d1c3fe50bcc7adfddddc7605f991fd1cfaf960c257eb65dd168186` |
| `learning_held_out_minus_0_5` | 23 | P5 | 7 | 2 | `1f8f1bdb0a7ebe3ff8b0a8f48de09ea3b436e8e2d56e47cbaf53b79d02eac36d` |
| `learning_held_out_minus_0_5` | 24 | P5 | 8 | 0 | `aff405dadb4573f677dcb0f247a0c793847623922ab65b5b681dd8f09fc2fe44` |
| `learning_held_out_minus_0_5` | 25 | P5 | 8 | 1 | `d7c8a54763f8d101c3e9486390a31e2ddabad12bd9f5267370aef5e9e7485949` |
| `learning_held_out_minus_0_5` | 26 | P5 | 8 | 2 | `ef17ad0cad4a15e8a5332bf7f6cb1c56c77c3a09e946886a779ab7324e92aaae` |
| `learning_held_out_minus_0_5` | 27 | P5 | 9 | 0 | `64ecf62f6d16156006ae5c2454830696e432efd7723db175e71b1aba4f6326fe` |
| `learning_held_out_minus_0_5` | 28 | P5 | 9 | 1 | `63675f1e9ef2106b1c1a93c7242dcd91a61f9c63fbc0e96a4714f6937759f9a5` |
| `learning_held_out_minus_0_5` | 29 | P5 | 9 | 2 | `3d80466dbf80402073d3cd833ca18c5af1f064f14a06ce587db16088a7f815d8` |

## Experiments and software

| Experiment | File SHA-256 | Reference | Episodes | Decisions | Their time (s) |
| --- | --- | --- | --- | --- | --- |
| `air_bias_held_out_minus_0_5` | `ca2b9f63cd172214079b08a2db8f31c84fd15b5a2972fc2aa9e1b9b7a5c8656f` | none | 50 | 342720 | 19.93 |
| `learning_held_out_minus_0_5` | `0d007c60d9de8412a1b3cb7b62cc67ac186cd68698b1da3125be2004c9baa68b` | none | 30 | 60480 | 9.09 |

`air_bias_held_out_minus_0_5` ran with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf; scored with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf.

`learning_held_out_minus_0_5` ran with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit cc8cc214; scored with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit cc8cc214.

The runner records no wall time for an experiment: the decisions' time is the policies' own, on the runner's timer.
