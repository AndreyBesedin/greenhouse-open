# Benchmark `climate-spring-air-bias-plus-0-5`, version 1: a report

- **Benchmark:** `climate-spring-air-bias-plus-0-5` version 1, SHA-256 `a92aa60ce6c460ecfe44331fee11ccd41f2b3abf6e9060637e0f96a985ef6d50`.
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
| P1 | 995 | 1062 | 1090 | 1035 | 963 | 800 | 875 | 603 | 708 | 978 | 910.9 |
| P2 | 4592 | 5865 | 5392 | 4930 | 4268 | 4741 | 4869 | 4107 | 4476 | 5480 | 4872 |
| P3 | 8885 | 9959 | 9498 | 8058 | 8557 | 1.088e+04 | 1.03e+04 | 9342 | 1.039e+04 | 1.019e+04 | 9606 |
| P4 | 1.038e+04 | 1.141e+04 | 1.07e+04 | 9528 | 9997 | 1.191e+04 | 1.146e+04 | 1.059e+04 | 1.15e+04 | 1.179e+04 | 1.093e+04 |
| P5 | 1449 ± 216.7 | 1554 ± 147.6 | 1405 ± 34.24 | 1718 ± 231.7 | 1397 ± 160.7 | 1431 ± 191.1 | 1398 ± 236.2 | 1756 ± 428.1 | 1538 ± 273 | 1484 ± 154.8 | 1513 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -8885 | -9959 | -9498 | -8058 | -8557 | -1.088e+04 | -1.03e+04 | -9342 | -1.039e+04 | -1.019e+04 | -9606 | -1.011e+04 to -9064 | 10 |
| P1 | -7890 | -8897 | -8408 | -7023 | -7594 | -1.008e+04 | -9427 | -8739 | -9683 | -9216 | -8696 | -9241 to -8111 | 10 |
| P2 | -4293 | -4094 | -4106 | -3128 | -4289 | -6138 | -5433 | -5235 | -5915 | -4714 | -4734 | -5281 to -4188 | 10 |
| P4 | 1496 | 1447 | 1199 | 1470 | 1440 | 1030 | 1161 | 1249 | 1105 | 1593 | 1319 | 1204 to 1429 | 10 |
| P5 | -7436 | -8405 | -8093 | -6340 | -7160 | -9448 | -8904 | -7586 | -8853 | -8710 | -8094 | -8627 to -7516 | 10 |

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
| P0 | 1.216e-05 | 1.864e-05 | 1.077e-05 | 1.641e-05 | 1.223e-05 | 9.41e-06 | 9.79e-06 | 1.451e-05 | 1.206e-05 | 1.373e-05 | 1.297e-05 |
| P1 | 6.233e-05 | 0.000119 | 0.0001401 | 9.069e-05 | 8.333e-05 | 8.417e-05 | 0.0001002 | 0.0001097 | 0.000129 | 0.00012 | 0.0001038 |
| P2 | 0.0001636 | 0.0001876 | 9.451e-05 | 0.0001605 | 0.0001915 | 0.000179 | 0.0002082 | 0.0001326 | 0.0001268 | 0.000363 | 0.0001807 |
| P3 | 0.0001415 | 0.0001229 | 0.0001337 | 0.0002416 | 0.0001099 | 0.0001422 | 0.0001381 | 0.0001419 | 0.0003505 | 0.000381 | 0.0001903 |
| P4 | 0.0001802 | 0.0001865 | 0.0005346 | 0.0002112 | 0.0004489 | 0.0001882 | 0.000277 | 0.0003743 | 0.0003173 | 0.0005396 | 0.0003258 |
| P5 | 0.0008057 ± 0.0001109 | 0.0008529 ± 9.572e-05 | 0.0006689 ± 0.0001778 | 0.0008187 ± 0.0004526 | 0.0008645 ± 0.0001896 | 0.0009378 ± 0.0001874 | 0.000816 ± 0.000117 | 0.0006701 ± 0.0001903 | 0.0008616 ± 0.0001188 | 0.0005479 ± 0.0001148 | 0.0007844 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -0.0001293 | -0.0001042 | -0.0001229 | -0.0002252 | -9.767e-05 | -0.0001328 | -0.0001284 | -0.0001274 | -0.0003385 | -0.0003673 | -0.0001774 | -0.0002409 to -0.0001245 | 10 |
| P1 | -7.916e-05 | -3.912e-06 | 6.453e-06 | -0.0001509 | -2.657e-05 | -5.807e-05 | -3.799e-05 | -3.226e-05 | -0.0002216 | -0.000261 | -8.65e-05 | -0.0001453 to -3.654e-05 | 10 |
| P2 | 2.209e-05 | 6.475e-05 | -3.915e-05 | -8.11e-05 | 8.158e-05 | 3.676e-05 | 7.008e-05 | -9.291e-06 | -0.0002237 | -1.801e-05 | -9.604e-06 | -6.856e-05 to 3.765e-05 | 10 |
| P4 | 3.869e-05 | 6.366e-05 | 0.0004009 | -3.042e-05 | 0.000339 | 4.599e-05 | 0.0001389 | 0.0002324 | -3.323e-05 | 0.0001586 | 0.0001354 | 5.208e-05 to 0.0002239 | 10 |
| P5 | 0.0006642 | 0.0007301 | 0.0005352 | 0.0005771 | 0.0007546 | 0.0007956 | 0.0006779 | 0.0005281 | 0.0005111 | 0.0001669 | 0.0005941 | 0.0004766 to 0.0006873 | 10 |

### `decision-time-median` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 3.627e-06 | 6.233e-06 | 3.563e-06 | 6.231e-06 | 3.884e-06 | 3.413e-06 | 3.876e-06 | 4.223e-06 | 4.83e-06 | 5.42e-06 | 4.53e-06 |
| P1 | 1.319e-05 | 4.01e-05 | 4.04e-05 | 2.537e-05 | 8.941e-06 | 8.431e-06 | 8.935e-06 | 8.302e-06 | 1.181e-05 | 1.327e-05 | 1.788e-05 |
| P2 | 4.051e-05 | 4.059e-05 | 2.735e-05 | 2.854e-05 | 3.951e-05 | 4.159e-05 | 4e-05 | 3.677e-05 | 2.727e-05 | 3.448e-05 | 3.566e-05 |
| P3 | 6.072e-05 | 5.746e-05 | 5.926e-05 | 6.904e-05 | 5.608e-05 | 6.268e-05 | 6.297e-05 | 5.376e-05 | 5.437e-05 | 5.035e-05 | 5.867e-05 |
| P4 | 8.279e-05 | 9.036e-05 | 0.0001158 | 8.876e-05 | 0.0001063 | 9.247e-05 | 8.246e-05 | 7.602e-05 | 7.489e-05 | 7.842e-05 | 8.882e-05 |
| P5 | 0.0001423 ± 7.076e-06 | 0.000146 ± 8.56e-06 | 0.0001388 ± 3.296e-07 | 0.0001624 ± 2.947e-05 | 0.0001619 ± 3.075e-05 | 0.0001413 ± 6.355e-06 | 0.0001426 ± 7.46e-06 | 0.0001413 ± 3.272e-06 | 0.0001418 ± 3.154e-06 | 0.0001372 ± 5.668e-06 | 0.0001455 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -5.709e-05 | -5.123e-05 | -5.57e-05 | -6.281e-05 | -5.22e-05 | -5.927e-05 | -5.909e-05 | -4.954e-05 | -4.954e-05 | -4.493e-05 | -5.414e-05 | -5.734e-05 to -5.087e-05 | 10 |
| P1 | -4.752e-05 | -1.736e-05 | -1.886e-05 | -4.367e-05 | -4.714e-05 | -5.425e-05 | -5.403e-05 | -4.546e-05 | -4.256e-05 | -3.708e-05 | -4.079e-05 | -4.764e-05 to -3.257e-05 | 10 |
| P2 | -2.02e-05 | -1.687e-05 | -3.192e-05 | -4.05e-05 | -1.657e-05 | -2.109e-05 | -2.297e-05 | -1.699e-05 | -2.71e-05 | -1.587e-05 | -2.301e-05 | -2.811e-05 to -1.878e-05 | 10 |
| P4 | 2.207e-05 | 3.29e-05 | 5.65e-05 | 1.972e-05 | 5.021e-05 | 2.979e-05 | 1.949e-05 | 2.226e-05 | 2.052e-05 | 2.807e-05 | 3.015e-05 | 2.317e-05 to 3.851e-05 | 10 |
| P5 | 8.158e-05 | 8.859e-05 | 7.954e-05 | 9.331e-05 | 0.0001058 | 7.863e-05 | 7.959e-05 | 8.753e-05 | 8.74e-05 | 8.683e-05 | 8.688e-05 | 8.252e-05 to 9.206e-05 | 10 |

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
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 8.625 ± 0.633 | 6.94 ± 0.3547 | 5.722 ± 0.447 | 6.741 ± 0.5212 | 7.898 ± 1.009 | 10.75 ± 1.386 | 9.977 ± 1.981 | 15.1 ± 3.305 | 12.81 ± 2.969 | 8.083 ± 0.4174 | 9.265 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 | 2.906 to 4.751 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 8.625 | 6.94 | 5.722 | 6.741 | 7.898 | 10.75 | 9.977 | 15.1 | 12.81 | 8.083 | 9.265 | 7.628 to 11.07 | 10 |

### `device-level-hours` v1, of `fan_right` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 8.625 ± 0.633 | 6.94 ± 0.3547 | 5.722 ± 0.447 | 6.741 ± 0.5212 | 7.898 ± 1.009 | 10.75 ± 1.386 | 9.977 ± 1.981 | 15.1 ± 3.305 | 12.81 ± 2.969 | 8.083 ± 0.4174 | 9.265 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 | 2.906 to 4.751 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 8.625 | 6.94 | 5.722 | 6.741 | 7.898 | 10.75 | 9.977 | 15.1 | 12.81 | 8.083 | 9.265 | 7.628 to 11.07 | 10 |

### `device-level-hours` v1, of `heater` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 5.764 | 6.764 | 6.611 | 6.819 | 5.681 | 4.986 | 5.014 | 3.542 | 4.181 | 6.319 | 5.568 |
| P2 | 5.186 | 7.028 | 6.894 | 7.003 | 5.469 | 4.419 | 4.625 | 3.133 | 3.647 | 6.353 | 5.376 |
| P3 | 6.389 | 8.292 | 8.112 | 8.25 | 6.643 | 5.545 | 5.726 | 4.198 | 4.712 | 7.582 | 6.545 |
| P4 | 5.739 | 7.706 | 7.568 | 7.531 | 6.018 | 4.937 | 5.153 | 3.605 | 4.126 | 6.908 | 5.929 |
| P5 | 5.607 ± 0.2559 | 7.987 ± 0.3008 | 7.783 ± 0.2729 | 7.928 ± 0.2593 | 5.9 ± 0.2647 | 4.638 ± 0.2892 | 4.839 ± 0.2768 | 3.048 ± 0.3759 | 3.613 ± 0.35 | 7.134 ± 0.241 | 5.848 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -6.389 | -8.292 | -8.112 | -8.25 | -6.643 | -5.545 | -5.726 | -4.198 | -4.712 | -7.582 | -6.545 | -7.405 to -5.659 | 10 |
| P1 | -0.6247 | -1.528 | -1.501 | -1.43 | -0.9626 | -0.5593 | -0.7122 | -0.6568 | -0.5317 | -1.262 | -0.9769 | -1.225 to -0.7416 | 10 |
| P2 | -1.202 | -1.264 | -1.218 | -1.247 | -1.174 | -1.126 | -1.101 | -1.065 | -1.065 | -1.229 | -1.169 | -1.212 to -1.124 | 10 |
| P4 | -0.6493 | -0.586 | -0.544 | -0.7186 | -0.6247 | -0.6089 | -0.5729 | -0.5935 | -0.5867 | -0.6739 | -0.6158 | -0.6481 to -0.5872 | 10 |
| P5 | -0.7812 | -0.3056 | -0.3291 | -0.3213 | -0.7432 | -0.9075 | -0.8868 | -1.15 | -1.099 | -0.4473 | -0.6971 | -0.8872 to -0.5052 | 10 |

### `device-level-hours` v1, of `roof_vent_1` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 |
| P3 | 1.935 | 1.488 | 1.233 | 0.6151 | 1.723 | 3.151 | 2.919 | 2.681 | 3.706 | 1.729 | 2.118 |
| P4 | 3.03 | 2.321 | 1.927 | 1.13 | 2.726 | 4.727 | 4.393 | 4.412 | 5.537 | 2.672 | 3.287 |
| P5 | 6.056 ± 0.5191 | 5.033 ± 0.4305 | 4.13 ± 0.3421 | 3.634 ± 0.6028 | 5.42 ± 0.4599 | 7.988 ± 0.6774 | 7.276 ± 0.5698 | 9.582 ± 2.001 | 9.021 ± 1.09 | 5.523 ± 0.4775 | 6.366 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.577 | 1.243 | 1.05 | 0.8571 | 1.446 | 2.141 | 2.058 | 2.728 | 2.538 | 1.399 | 1.704 | 1.342 to 2.088 | 10 |
| P4 | 1.095 | 0.8326 | 0.6933 | 0.5149 | 1.003 | 1.576 | 1.474 | 1.731 | 1.831 | 0.9439 | 1.169 | 0.9031 to 1.439 | 10 |
| P5 | 4.121 | 3.545 | 2.896 | 3.019 | 3.697 | 4.838 | 4.356 | 6.902 | 5.315 | 3.795 | 4.248 | 3.6 to 5.004 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

### `device-level-hours` v1, of `roof_vent_2` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 |
| P3 | 1.935 | 1.488 | 1.233 | 0.6151 | 1.723 | 3.151 | 2.919 | 2.681 | 3.706 | 1.729 | 2.118 |
| P4 | 3.03 | 2.321 | 1.927 | 1.13 | 2.726 | 4.727 | 4.393 | 4.412 | 5.537 | 2.672 | 3.287 |
| P5 | 6.056 ± 0.5191 | 5.033 ± 0.4305 | 4.13 ± 0.3421 | 3.634 ± 0.6028 | 5.42 ± 0.4599 | 7.988 ± 0.6774 | 7.276 ± 0.5698 | 9.582 ± 2.001 | 9.021 ± 1.09 | 5.523 ± 0.4775 | 6.366 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.577 | 1.243 | 1.05 | 0.8571 | 1.446 | 2.141 | 2.058 | 2.728 | 2.538 | 1.399 | 1.704 | 1.342 to 2.088 | 10 |
| P4 | 1.095 | 0.8326 | 0.6933 | 0.5149 | 1.003 | 1.576 | 1.474 | 1.731 | 1.831 | 0.9439 | 1.169 | 0.9031 to 1.439 | 10 |
| P5 | 4.121 | 3.545 | 2.896 | 3.019 | 3.697 | 4.838 | 4.356 | 6.902 | 5.315 | 3.795 | 4.248 | 3.6 to 5.004 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

### `device-level-hours` v1, of `roof_vent_3` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.511 | 2.731 | 2.283 | 1.472 | 3.169 | 5.292 | 4.978 | 5.408 | 6.244 | 3.128 | 3.822 |
| P3 | 1.935 | 1.488 | 1.233 | 0.6151 | 1.723 | 3.151 | 2.919 | 2.681 | 3.706 | 1.729 | 2.118 |
| P4 | 3.03 | 2.321 | 1.927 | 1.13 | 2.726 | 4.727 | 4.393 | 4.412 | 5.537 | 2.672 | 3.287 |
| P5 | 6.056 ± 0.5191 | 5.033 ± 0.4305 | 4.13 ± 0.3421 | 3.634 ± 0.6028 | 5.42 ± 0.4599 | 7.988 ± 0.6774 | 7.276 ± 0.5698 | 9.582 ± 2.001 | 9.021 ± 1.09 | 5.523 ± 0.4775 | 6.366 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.577 | 1.243 | 1.05 | 0.8571 | 1.446 | 2.141 | 2.058 | 2.728 | 2.538 | 1.399 | 1.704 | 1.342 to 2.088 | 10 |
| P4 | 1.095 | 0.8326 | 0.6933 | 0.5149 | 1.003 | 1.576 | 1.474 | 1.731 | 1.831 | 0.9439 | 1.169 | 0.9031 to 1.439 | 10 |
| P5 | 4.121 | 3.545 | 2.896 | 3.019 | 3.697 | 4.838 | 4.356 | 6.902 | 5.315 | 3.795 | 4.248 | 3.6 to 5.004 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

### `device-switches` v1, of `fan_left` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 5.111 ± 0.8389 | 3.889 ± 0.7698 | 4.444 ± 1.678 | 4.667 ± 0.3333 | 6.889 ± 3.863 | 6.611 ± 2.335 | 7.333 ± 4.163 | 7.889 ± 2.009 | 9 ± 3.215 | 4.556 ± 1.171 | 6.039 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 | 75.97 to 88.83 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 5.111 | 3.889 | 4.444 | 4.667 | 6.889 | 6.611 | 7.333 | 7.889 | 9 | 4.556 | 6.039 | 5.033 to 7.094 | 10 |

### `device-switches` v1, of `fan_right` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P5 | 5.111 ± 0.8389 | 3.889 ± 0.7698 | 4.444 ± 1.678 | 4.667 ± 0.3333 | 6.889 ± 3.863 | 6.611 ± 2.335 | 7.333 ± 4.163 | 7.889 ± 2.009 | 9 ± 3.215 | 4.556 ± 1.171 | 6.039 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 | 75.97 to 88.83 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P5 | 5.111 | 3.889 | 4.444 | 4.667 | 6.889 | 6.611 | 7.333 | 7.889 | 9 | 4.556 | 6.039 | 5.033 to 7.094 | 10 |

### `device-switches` v1, of `heater` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 138.3 | 151.7 | 157.3 | 149.5 | 136.3 | 119.7 | 120.3 | 84.83 | 100.5 | 145 | 130.3 |
| P2 | 300.7 | 339.2 | 353.8 | 332.8 | 304.3 | 263.5 | 273.5 | 202.5 | 230.3 | 317.3 | 291.8 |
| P3 | 609.2 | 695.5 | 734 | 700.8 | 653.7 | 606.8 | 636 | 607.2 | 596.3 | 658 | 649.8 |
| P4 | 598 | 681.5 | 739.3 | 678 | 646.5 | 575.5 | 601.5 | 568 | 568.3 | 633.7 | 629 |
| P5 | 77.72 ± 15.07 | 84.5 ± 6.888 | 85.94 ± 2.936 | 82.83 ± 5.449 | 83.28 ± 1.828 | 66.11 ± 5.741 | 67.33 ± 11.61 | 73.11 ± 15.1 | 73.11 ± 2.429 | 66.56 ± 6.503 | 76.05 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -609.2 | -695.5 | -734 | -700.8 | -653.7 | -606.8 | -636 | -607.2 | -596.3 | -658 | -649.8 | -678.9 to -623.4 | 10 |
| P1 | -470.8 | -543.8 | -576.7 | -551.3 | -517.3 | -487.2 | -515.7 | -522.3 | -495.8 | -513 | -519.4 | -538.4 to -501.2 | 10 |
| P2 | -308.5 | -356.3 | -380.2 | -368 | -349.3 | -343.3 | -362.5 | -404.7 | -366 | -340.7 | -357.9 | -372.6 to -342.9 | 10 |
| P4 | -11.17 | -14 | 5.333 | -22.83 | -7.167 | -31.33 | -34.5 | -39.17 | -28 | -24.33 | -20.72 | -28.52 to -12.22 | 10 |
| P5 | -531.4 | -611 | -648.1 | -618 | -570.4 | -540.7 | -568.7 | -534.1 | -523.2 | -591.4 | -573.7 | -599.6 to -549.7 | 10 |

### `device-switches` v1, of `roof_vent_1` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 |
| P3 | 246.7 | 245.3 | 199.7 | 155.3 | 216.8 | 316.2 | 288 | 246.2 | 287.2 | 255.7 | 245.7 |
| P4 | 331.8 | 317.8 | 252.5 | 232.7 | 289.2 | 382.8 | 348.7 | 310.2 | 346.3 | 340.8 | 315.3 |
| P5 | 41.44 ± 6.111 | 42.72 ± 7.793 | 32.83 ± 1.641 | 50.72 ± 9.443 | 32.5 ± 5.102 | 40.11 ± 8.008 | 35.28 ± 8.709 | 51.67 ± 15.04 | 42.83 ± 11.33 | 45.56 ± 8.645 | 41.57 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -167.7 | -146.3 | -120.7 | -79 | -149.8 | -225.5 | -209 | -177.2 | -203.5 | -156.7 | -163.5 | -188 to -137.2 | 10 |
| P4 | 85.17 | 72.5 | 52.83 | 77.33 | 72.33 | 66.67 | 60.67 | 64 | 59.17 | 85.17 | 69.58 | 63.32 to 75.95 | 10 |
| P5 | -205.2 | -202.6 | -166.8 | -104.6 | -184.3 | -276.1 | -252.7 | -194.5 | -244.3 | -210.1 | -204.1 | -230.8 to -174.6 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

### `device-switches` v1, of `roof_vent_2` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 |
| P3 | 246.7 | 245.3 | 199.7 | 155.3 | 216.8 | 316.2 | 288 | 246.2 | 287.2 | 255.7 | 245.7 |
| P4 | 331.8 | 317.8 | 252.5 | 232.7 | 289.2 | 382.8 | 348.7 | 310.2 | 346.3 | 340.8 | 315.3 |
| P5 | 41.44 ± 6.111 | 42.72 ± 7.793 | 32.83 ± 1.641 | 50.72 ± 9.443 | 32.5 ± 5.102 | 40.11 ± 8.008 | 35.28 ± 8.709 | 51.67 ± 15.04 | 42.83 ± 11.33 | 45.56 ± 8.645 | 41.57 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -167.7 | -146.3 | -120.7 | -79 | -149.8 | -225.5 | -209 | -177.2 | -203.5 | -156.7 | -163.5 | -188 to -137.2 | 10 |
| P4 | 85.17 | 72.5 | 52.83 | 77.33 | 72.33 | 66.67 | 60.67 | 64 | 59.17 | 85.17 | 69.58 | 63.32 to 75.95 | 10 |
| P5 | -205.2 | -202.6 | -166.8 | -104.6 | -184.3 | -276.1 | -252.7 | -194.5 | -244.3 | -210.1 | -204.1 | -230.8 to -174.6 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

### `device-switches` v1, of `roof_vent_3` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 79 | 99 | 79 | 76.33 | 67 | 90.67 | 79 | 69 | 83.67 | 99 | 82.17 |
| P3 | 246.7 | 245.3 | 199.7 | 155.3 | 216.8 | 316.2 | 288 | 246.2 | 287.2 | 255.7 | 245.7 |
| P4 | 331.8 | 317.8 | 252.5 | 232.7 | 289.2 | 382.8 | 348.7 | 310.2 | 346.3 | 340.8 | 315.3 |
| P5 | 41.44 ± 6.111 | 42.72 ± 7.793 | 32.83 ± 1.641 | 50.72 ± 9.443 | 32.5 ± 5.102 | 40.11 ± 8.008 | 35.28 ± 8.709 | 51.67 ± 15.04 | 42.83 ± 11.33 | 45.56 ± 8.645 | 41.57 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -167.7 | -146.3 | -120.7 | -79 | -149.8 | -225.5 | -209 | -177.2 | -203.5 | -156.7 | -163.5 | -188 to -137.2 | 10 |
| P4 | 85.17 | 72.5 | 52.83 | 77.33 | 72.33 | 66.67 | 60.67 | 64 | 59.17 | 85.17 | 69.58 | 63.32 to 75.95 | 10 |
| P5 | -205.2 | -202.6 | -166.8 | -104.6 | -184.3 | -276.1 | -252.7 | -194.5 | -244.3 | -210.1 | -204.1 | -230.8 to -174.6 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

### `heat-given` v1 (MJ m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 32.42 | 38.05 | 37.19 | 38.36 | 31.95 | 28.05 | 28.2 | 19.92 | 23.52 | 35.55 | 31.32 |
| P2 | 29.17 | 39.53 | 38.78 | 39.39 | 30.77 | 24.86 | 26.02 | 17.63 | 20.52 | 35.73 | 30.24 |
| P3 | 35.94 | 46.64 | 45.63 | 46.4 | 37.37 | 31.19 | 32.21 | 23.62 | 26.51 | 42.65 | 36.82 |
| P4 | 32.28 | 43.35 | 42.57 | 42.36 | 33.85 | 27.77 | 28.99 | 20.28 | 23.21 | 38.86 | 33.35 |
| P5 | 31.54 ± 1.439 | 44.92 ± 1.692 | 43.78 ± 1.535 | 44.6 ± 1.459 | 33.19 ± 1.489 | 26.09 ± 1.627 | 27.22 ± 1.557 | 17.15 ± 2.115 | 20.33 ± 1.969 | 40.13 ± 1.355 | 32.89 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -35.94 | -46.64 | -45.63 | -46.4 | -37.37 | -31.19 | -32.21 | -23.62 | -26.51 | -42.65 | -36.82 | -41.65 to -31.83 | 10 |
| P1 | -3.514 | -8.597 | -8.442 | -8.045 | -5.415 | -3.146 | -4.006 | -3.695 | -2.991 | -7.099 | -5.495 | -6.891 to -4.172 | 10 |
| P2 | -6.764 | -7.112 | -6.848 | -7.013 | -6.602 | -6.334 | -6.194 | -5.991 | -5.991 | -6.912 | -6.576 | -6.816 to -6.322 | 10 |
| P4 | -3.652 | -3.296 | -3.06 | -4.042 | -3.514 | -3.425 | -3.223 | -3.338 | -3.3 | -3.791 | -3.464 | -3.646 to -3.303 | 10 |
| P5 | -4.394 | -1.719 | -1.851 | -1.808 | -4.18 | -5.104 | -4.988 | -6.471 | -6.181 | -2.516 | -3.921 | -4.991 to -2.842 | 10 |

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
| P1 | 39.33 | 43.93 | 41.5 | 31.43 | 38.38 | 44.8 | 45.35 | 35.37 | 44.4 | 41.05 | 40.55 |
| P2 | 5.583 | 8.817 | 9.767 | 8.15 | 7.1 | 7.967 | 7.583 | 9.617 | 11.75 | 6.8 | 8.313 |
| P3 | 8.817 | 7.8 | 7.9 | 5.717 | 8.717 | 14.25 | 13.22 | 12.6 | 18.32 | 7.967 | 10.53 |
| P4 | 12.33 | 13.43 | 14.12 | 14.63 | 12.75 | 14.63 | 14.05 | 16.47 | 18.05 | 13.07 | 14.35 |
| P5 | 1.617 ± 0.9329 | 0.6444 ± 0.3216 | 1.078 ± 0.6421 | 0.9444 ± 0.5521 | 1.65 ± 0.4206 | 5.511 ± 1.273 | 4.583 ± 0.6658 | 10.79 ± 4.072 | 11.18 ± 2.323 | 0.65 ± 0.1202 | 3.864 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 34.33 | 40.95 | 38.68 | 30.37 | 34.02 | 33.58 | 35.52 | 26.2 | 28.85 | 36.75 | 33.92 | 31.24 to 36.55 | 10 |
| P1 | 30.52 | 36.13 | 33.6 | 25.72 | 29.67 | 30.55 | 32.13 | 22.77 | 26.08 | 33.08 | 30.02 | 27.56 to 32.37 | 10 |
| P2 | -3.233 | 1.017 | 1.867 | 2.433 | -1.617 | -6.283 | -5.633 | -2.983 | -6.567 | -1.167 | -2.217 | -4.155 to -0.245 | 10 |
| P4 | 3.517 | 5.633 | 6.217 | 8.917 | 4.033 | 0.3833 | 0.8333 | 3.867 | -0.2667 | 5.1 | 3.823 | 2.162 to 5.537 | 10 |
| P5 | -7.2 | -7.156 | -6.822 | -4.772 | -7.067 | -8.739 | -8.633 | -1.811 | -7.139 | -7.317 | -6.666 | -7.68 to -5.363 | 10 |

### `hours-temperature-outside-band-by-night` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 68.32 | 69.72 | 70.05 | 70.55 | 68.53 | 66.97 | 67.38 | 61.37 | 65.82 | 69.67 | 67.84 |
| P1 | 29.12 | 35.35 | 35.43 | 33.98 | 33.4 | 31.18 | 32.58 | 34.15 | 33.67 | 34.3 | 33.32 |
| P2 | 24.97 | 30.73 | 29.27 | 31.37 | 25.08 | 22.78 | 23.07 | 20.22 | 21.43 | 29.4 | 25.83 |
| P3 | 1.5 | 1.583 | 1.35 | 1.567 | 0.9333 | 1.217 | 1.3 | 1.7 | 1.983 | 1.817 | 1.495 |
| P4 | 3.7 | 7.917 | 7.55 | 7.5 | 2.95 | 2.233 | 3.183 | 1.067 | 0.7167 | 5.85 | 4.267 |
| P5 | 0.2056 ± 0.1751 | 0.005556 ± 0.009623 | 0.005556 ± 0.009623 | 0.005556 ± 0.009623 | 0.25 ± 0.2028 | 1.294 ± 1.438 | 0.7611 ± 0.6834 | 7.7 ± 7.871 | 4.722 ± 4.28 | 0.15 ± 0.07638 | 1.51 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 66.82 | 68.13 | 68.7 | 68.98 | 67.6 | 65.75 | 66.08 | 59.67 | 63.83 | 67.85 | 66.34 | 64.52 to 67.79 | 10 |
| P1 | 27.62 | 33.77 | 34.08 | 32.42 | 32.47 | 29.97 | 31.28 | 32.45 | 31.68 | 32.48 | 31.82 | 30.63 to 32.84 | 10 |
| P2 | 23.47 | 29.15 | 27.92 | 29.8 | 24.15 | 21.57 | 21.77 | 18.52 | 19.45 | 27.58 | 24.34 | 21.95 to 26.74 | 10 |
| P4 | 2.2 | 6.333 | 6.2 | 5.933 | 2.017 | 1.017 | 1.883 | -0.6333 | -1.267 | 4.033 | 2.772 | 1.175 to 4.432 | 10 |
| P5 | -1.294 | -1.578 | -1.344 | -1.561 | -0.6833 | 0.07778 | -0.5389 | 6 | 2.739 | -1.667 | 0.015 | -1.219 to 1.647 | 10 |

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
| P1 | 5.359 | 6.481 | 6.072 | 4.693 | 5.667 | 7.07 | 7.015 | 5.434 | 7.704 | 6.312 | 6.181 |
| P2 | 1.538 | 2.213 | 2.108 | 2.207 | 1.613 | 1.378 | 1.4 | 1.004 | 1.304 | 1.987 | 1.675 |
| P3 | 1.03 | 1.303 | 1.293 | 1.282 | 1.059 | 1.033 | 1.018 | 0.8792 | 1.143 | 1.201 | 1.124 |
| P4 | 1.203 | 1.619 | 1.628 | 1.61 | 1.275 | 1.103 | 1.13 | 0.9226 | 1.124 | 1.45 | 1.306 |
| P5 | 0.8078 ± 0.02905 | 1.137 ± 0.04042 | 1.11 ± 0.03745 | 1.13 ± 0.03322 | 0.8489 ± 0.03197 | 0.7608 ± 0.0252 | 0.757 ± 0.03366 | 0.6724 ± 0.04807 | 0.8259 ± 0.01909 | 1.018 ± 0.03345 | 0.9068 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 17.78 | 23.62 | 22.52 | 21.83 | 18.19 | 16.95 | 17.28 | 11.09 | 14.68 | 21.86 | 18.58 | 16.23 to 20.81 | 10 |
| P1 | 4.329 | 5.178 | 4.779 | 3.411 | 4.608 | 6.037 | 5.997 | 4.555 | 6.561 | 5.111 | 5.056 | 4.502 to 5.607 | 10 |
| P2 | 0.5084 | 0.9096 | 0.8153 | 0.9251 | 0.5539 | 0.3448 | 0.3824 | 0.125 | 0.1607 | 0.785 | 0.551 | 0.3752 to 0.7256 | 10 |
| P4 | 0.1729 | 0.3158 | 0.3345 | 0.3272 | 0.2156 | 0.06968 | 0.1123 | 0.04339 | -0.01913 | 0.2484 | 0.1821 | 0.1064 to 0.2561 | 10 |
| P5 | -0.222 | -0.1663 | -0.1831 | -0.1527 | -0.2101 | -0.2722 | -0.2605 | -0.2068 | -0.3171 | -0.1832 | -0.2174 | -0.2493 to -0.1886 | 10 |

### `temperature-outside-band-by-day` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 176.3 | 208.2 | 201.4 | 147.1 | 182.2 | 218.7 | 220.5 | 158.1 | 231.2 | 190.9 | 193.5 |
| P1 | 116.2 | 113.1 | 104.9 | 56.41 | 113 | 174.3 | 167.8 | 120.9 | 194.6 | 117.1 | 127.8 |
| P2 | 4.251 | 7.694 | 7.569 | 6.612 | 5.243 | 6 | 5.391 | 6.721 | 11.36 | 5.558 | 6.64 |
| P3 | 4.001 | 4.199 | 4.701 | 3.736 | 3.877 | 7.679 | 6.367 | 7.948 | 13.85 | 3.958 | 6.032 |
| P4 | 12.17 | 15.36 | 16.42 | 16.04 | 13.37 | 13.09 | 12.76 | 13.44 | 17.8 | 13.96 | 14.44 |
| P5 | 0.5299 ± 0.2326 | 0.3464 ± 0.06888 | 0.3979 ± 0.1195 | 0.3704 ± 0.1148 | 0.5254 ± 0.1772 | 3.385 ± 0.4166 | 2.392 ± 0.1708 | 6.219 ± 1.888 | 9.745 ± 0.8251 | 0.373 ± 0.0303 | 2.428 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 172.3 | 204 | 196.7 | 143.4 | 178.3 | 211 | 214.1 | 150.2 | 217.4 | 186.9 | 187.4 | 171.2 to 202 | 10 |
| P1 | 112.2 | 108.9 | 100.2 | 52.68 | 109.1 | 166.6 | 161.5 | 113 | 180.8 | 113.1 | 121.8 | 99.08 to 143.9 | 10 |
| P2 | 0.2491 | 3.495 | 2.867 | 2.877 | 1.366 | -1.679 | -0.9757 | -1.227 | -2.488 | 1.6 | 0.6085 | -0.6462 to 1.86 | 10 |
| P4 | 8.171 | 11.16 | 11.71 | 12.3 | 9.492 | 5.41 | 6.397 | 5.493 | 3.946 | 10 | 8.409 | 6.65 to 10.14 | 10 |
| P5 | -3.471 | -3.853 | -4.303 | -3.366 | -3.352 | -4.293 | -3.975 | -1.728 | -4.104 | -3.585 | -3.603 | -3.978 to -3.123 | 10 |

### `temperature-outside-band-by-night` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 446 | 616.6 | 587 | 620.3 | 453.5 | 375.2 | 385.2 | 235.3 | 292 | 572.1 | 458.3 |
| P1 | 35.34 | 71.17 | 66.36 | 67.95 | 49.18 | 37.94 | 42.41 | 43.57 | 42.5 | 63.6 | 52 |
| P2 | 22.63 | 33.02 | 30.29 | 34.04 | 22.8 | 19.15 | 19.52 | 12.02 | 14.94 | 30.79 | 23.92 |
| P3 | 0.2818 | 0.2525 | 0.2542 | 0.2147 | 0.183 | 0.6789 | 0.6237 | 1.615 | 2.088 | 0.4399 | 0.6632 |
| P4 | 0.9262 | 2.371 | 2.247 | 2.201 | 0.816 | 0.4543 | 0.664 | 0.3594 | 0.2635 | 1.885 | 1.219 |
| P5 | 0.02698 ± 0.01706 | 0.0002455 ± 0.0004252 | 0.0001977 ± 0.0003424 | 0.0007264 ± 0.001258 | 0.02748 ± 0.02604 | 0.166 ± 0.1602 | 0.08473 ± 0.05829 | 1.86 ± 2.042 | 0.791 ± 0.6635 | 0.02039 ± 0.009983 | 0.2978 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 445.7 | 616.3 | 586.8 | 620.1 | 453.3 | 374.5 | 384.6 | 233.6 | 289.9 | 571.6 | 457.7 | 376.1 to 537.1 | 10 |
| P1 | 35.05 | 70.91 | 66.11 | 67.73 | 49 | 37.26 | 41.78 | 41.96 | 40.41 | 63.16 | 51.34 | 43.31 to 59.8 | 10 |
| P2 | 22.35 | 32.77 | 30.04 | 33.82 | 22.62 | 18.47 | 18.9 | 10.4 | 12.85 | 30.35 | 23.26 | 18.39 to 28.07 | 10 |
| P4 | 0.6444 | 2.119 | 1.993 | 1.986 | 0.633 | -0.2246 | 0.04031 | -1.256 | -1.825 | 1.445 | 0.5555 | -0.2967 to 1.341 | 10 |
| P5 | -0.2548 | -0.2523 | -0.254 | -0.2139 | -0.1555 | -0.5129 | -0.539 | 0.2446 | -1.297 | -0.4195 | -0.3654 | -0.6186 to -0.1578 | 10 |

## Feasibility

An episode meets a constraint when how far outside its bounds it went, integrated, is within the benchmark's tolerance. Each episode that does not is named here, and kept in every other table.

### `air-temperature-by-day`: `temperature-outside-band-by-day` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 4 | 6 | 0 |
| P3 | 6 | 4 | 0 |
| P4 | 0 | 10 | 0 |
| P5 | 25 | 5 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 176.3 K·h
- P0: episode 5 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 208.2 K·h
- P0: episode 10 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 201.4 K·h
- P0: episode 15 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 147.1 K·h
- P0: episode 20 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 182.2 K·h
- P0: episode 25 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 218.7 K·h
- P0: episode 30 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 220.5 K·h
- P0: episode 35 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 158.1 K·h
- P0: episode 40 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 231.2 K·h
- P0: episode 45 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 190.9 K·h
- P1: episode 1 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 116.2 K·h
- P1: episode 6 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 113.1 K·h
- P1: episode 11 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 104.9 K·h
- P1: episode 16 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 56.41 K·h
- P1: episode 21 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 113 K·h
- P1: episode 26 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 174.3 K·h
- P1: episode 31 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 167.8 K·h
- P1: episode 36 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 120.9 K·h
- P1: episode 41 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 194.6 K·h
- P1: episode 46 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 117.1 K·h
- P2: episode 7 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 7.694 K·h
- P2: episode 12 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 7.569 K·h
- P2: episode 17 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 6.612 K·h
- P2: episode 27 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 6 K·h
- P2: episode 37 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 6.721 K·h
- P2: episode 42 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 11.36 K·h
- P3: episode 28 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 7.679 K·h
- P3: episode 33 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 6.367 K·h
- P3: episode 38 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 7.948 K·h
- P3: episode 43 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 13.85 K·h
- P4: episode 4 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 12.17 K·h
- P4: episode 9 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 15.36 K·h
- P4: episode 14 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 16.42 K·h
- P4: episode 19 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 16.04 K·h
- P4: episode 24 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 13.37 K·h
- P4: episode 29 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 13.09 K·h
- P4: episode 34 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 12.76 K·h
- P4: episode 39 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 13.44 K·h
- P4: episode 44 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 17.8 K·h
- P4: episode 49 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 13.96 K·h
- P5: episode 21 of `learning_held_out_plus_0_5` (condition 7, seed 0), 6.661 K·h
- P5: episode 22 of `learning_held_out_plus_0_5` (condition 7, seed 1), 7.847 K·h
- P5: episode 24 of `learning_held_out_plus_0_5` (condition 8, seed 0), 9.917 K·h
- P5: episode 25 of `learning_held_out_plus_0_5` (condition 8, seed 1), 10.47 K·h
- P5: episode 26 of `learning_held_out_plus_0_5` (condition 8, seed 2), 8.848 K·h

### `air-temperature-by-night`: `temperature-outside-band-by-night` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 0 | 10 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |
| P5 | 30 | 0 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 446 K·h
- P0: episode 5 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 616.6 K·h
- P0: episode 10 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 587 K·h
- P0: episode 15 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 620.3 K·h
- P0: episode 20 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 453.5 K·h
- P0: episode 25 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 375.2 K·h
- P0: episode 30 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 385.2 K·h
- P0: episode 35 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 235.3 K·h
- P0: episode 40 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 292 K·h
- P0: episode 45 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 572.1 K·h
- P1: episode 1 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 35.34 K·h
- P1: episode 6 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 71.17 K·h
- P1: episode 11 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 66.36 K·h
- P1: episode 16 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 67.95 K·h
- P1: episode 21 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 49.18 K·h
- P1: episode 26 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 37.94 K·h
- P1: episode 31 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 42.41 K·h
- P1: episode 36 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 43.57 K·h
- P1: episode 41 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 42.5 K·h
- P1: episode 46 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 63.6 K·h
- P2: episode 2 of `air_bias_held_out_plus_0_5` (condition 0, seed none), 22.63 K·h
- P2: episode 7 of `air_bias_held_out_plus_0_5` (condition 1, seed none), 33.02 K·h
- P2: episode 12 of `air_bias_held_out_plus_0_5` (condition 2, seed none), 30.29 K·h
- P2: episode 17 of `air_bias_held_out_plus_0_5` (condition 3, seed none), 34.04 K·h
- P2: episode 22 of `air_bias_held_out_plus_0_5` (condition 4, seed none), 22.8 K·h
- P2: episode 27 of `air_bias_held_out_plus_0_5` (condition 5, seed none), 19.15 K·h
- P2: episode 32 of `air_bias_held_out_plus_0_5` (condition 6, seed none), 19.52 K·h
- P2: episode 37 of `air_bias_held_out_plus_0_5` (condition 7, seed none), 12.02 K·h
- P2: episode 42 of `air_bias_held_out_plus_0_5` (condition 8, seed none), 14.94 K·h
- P2: episode 47 of `air_bias_held_out_plus_0_5` (condition 9, seed none), 30.79 K·h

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
| P1 | 31.32 | 73.87 | no |
| P2 | 30.24 | 34.15 | yes |
| P3 | 36.82 | 12.02 | no |
| P4 | 33.35 | 18.62 | no |
| P5 | 32.89 | 5.374 | yes |

## Priced ranking

### `priced-score` v1 (currency m⁻²)

Worked out again from the measures it weighs, at the benchmark's prices, its penalty prices (`temperature-by-day-penalty`, `temperature-by-night-penalty`, `humidity-penalty`) at half, as stated and double, and its other prices as stated; each a mean over the conditions, ranked the least first. Its penalties are a convention the benchmark states, not a loss a greenhouse measured; it is shown beside the measures it weighs, never in their place.

| Policy | ×0.5 | ×0.5 rank | ×1 | ×1 rank | ×2 | ×2 rank |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | 9.852 | 6 | 19.7 | 6 | 39.41 | 6 |
| P1 | 3.483 | 5 | 6.181 | 5 | 11.58 | 5 |
| P2 | 1.217 | 4 | 1.675 | 4 | 2.592 | 4 |
| P3 | 1.024 | 2 | 1.124 | 2 | 1.325 | 2 |
| P4 | 1.071 | 3 | 1.306 | 3 | 1.776 | 3 |
| P5 | 0.8659 | 1 | 0.9068 | 1 | 0.9886 | 1 |

The ranking is the same at half, the stated and double penalty prices.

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
| `air_bias_held_out_plus_0_5` | 0 | P0 | 0 | none | `6f83a8fb059affd878f7fc2aebbe3ee5332d2e0c0a8b1cf88658124f51dcab20` |
| `air_bias_held_out_plus_0_5` | 1 | P1 | 0 | none | `038da2d8eec0c3b375713c1f2740c9af12bcf8e11456e4e66cccb14452baa6c1` |
| `air_bias_held_out_plus_0_5` | 2 | P2 | 0 | none | `fa823cd27058b4c1453f44debdbf49b17e83976a2ba4858e947d2fe626ef1e3d` |
| `air_bias_held_out_plus_0_5` | 3 | P3 | 0 | none | `e3c1e800d34ded53fcfa1d2b135149f2689cc080e73fab4ae0f17dc8ba36ce51` |
| `air_bias_held_out_plus_0_5` | 4 | P4 | 0 | none | `a479db8249ee74e0f65d29cd5cf6544f4362ca856dc84c77a4dfaf1bdf7d967b` |
| `air_bias_held_out_plus_0_5` | 5 | P0 | 1 | none | `20e7c40447382bfe46f190b9603b99c1c160a8a5b8016d7a65c54e0077fddb5e` |
| `air_bias_held_out_plus_0_5` | 6 | P1 | 1 | none | `cd25cb5c3b59fe7f66f3337b7e70843cb23689a9b268e0a0418ac9d632d6a3f2` |
| `air_bias_held_out_plus_0_5` | 7 | P2 | 1 | none | `7e86caa63ea6bddc607687e82868c3bdfdb89f814231fc61a6d7e217f2db11ee` |
| `air_bias_held_out_plus_0_5` | 8 | P3 | 1 | none | `184a0b7a8a3911b72ed7c89094e2e42aac2869c16a4fb500630814406b8583ba` |
| `air_bias_held_out_plus_0_5` | 9 | P4 | 1 | none | `c60f0f0a91fae23bcff0e39569825844d2d10057961cf492c4b6694f00d2dc3c` |
| `air_bias_held_out_plus_0_5` | 10 | P0 | 2 | none | `5f2d33144984865009e3f317cb0042a5a1ec962aa72206439fea9afdb4e1f219` |
| `air_bias_held_out_plus_0_5` | 11 | P1 | 2 | none | `9b43b466e53469300baec8bb7405757a28a2dc529056c7fbf73cf9164f834382` |
| `air_bias_held_out_plus_0_5` | 12 | P2 | 2 | none | `5aca2a802166416f8f27d82c8c842408b0816ed625c2245f8c9a893a1993f25c` |
| `air_bias_held_out_plus_0_5` | 13 | P3 | 2 | none | `0dce952daf0ce3c411bf48597957c698f91e726ee3e49da171bc2c81ca155889` |
| `air_bias_held_out_plus_0_5` | 14 | P4 | 2 | none | `79e68b9d39231dae1ea896e973315481f004c077e881ae8a45fbd847b0c70cfa` |
| `air_bias_held_out_plus_0_5` | 15 | P0 | 3 | none | `0a6347801ffd82e61eec5b1532299b35145ea8a6089676ea5af77e823ef6f033` |
| `air_bias_held_out_plus_0_5` | 16 | P1 | 3 | none | `0c0051117a6f9e0c1f4021af544b04a9a25083650fc5dfc436e0cad2a5b1fd95` |
| `air_bias_held_out_plus_0_5` | 17 | P2 | 3 | none | `89effffded3e0af6b4362e02981fd36d3949af8154db2be5237881e053afbe48` |
| `air_bias_held_out_plus_0_5` | 18 | P3 | 3 | none | `7d65d997a275532727bf25748a4cd9346f71bfef2b1b21fdd188e6db6177f3e4` |
| `air_bias_held_out_plus_0_5` | 19 | P4 | 3 | none | `7d0c3e037f0e7b6271107f943970b8176f8b8664fac1d3eb95c2458954c4be80` |
| `air_bias_held_out_plus_0_5` | 20 | P0 | 4 | none | `63c1f1c3ba9478885adb1afebbbbe62265f87a1919024fbc641970fae93868f7` |
| `air_bias_held_out_plus_0_5` | 21 | P1 | 4 | none | `341a34c089ac3b28d761f44ebd8731ea71f8fb2e9844fb5271c64f728a927a9b` |
| `air_bias_held_out_plus_0_5` | 22 | P2 | 4 | none | `598a62a9caa98c9412eef933a97254eea40b17fd8ad29fc09aadead883ba0ddd` |
| `air_bias_held_out_plus_0_5` | 23 | P3 | 4 | none | `fab4f36f104c690bcafa37ad4824a2fceac052880776ae601d28ca4ea8070601` |
| `air_bias_held_out_plus_0_5` | 24 | P4 | 4 | none | `a67b6a6ad80e48e902f7f58f902a3f59e710be9e5255ce62026ff10777385b78` |
| `air_bias_held_out_plus_0_5` | 25 | P0 | 5 | none | `183d9b0626e722a1ba43e0526079ed296a3e94a9ff9cfe0ebdbbfe4de3c71c6f` |
| `air_bias_held_out_plus_0_5` | 26 | P1 | 5 | none | `7b3e61cb2e763c007b1d02248604c879ba48bbb8424e42be72cad16897360281` |
| `air_bias_held_out_plus_0_5` | 27 | P2 | 5 | none | `4f8a98b5a8963557e949c09e6030c7edab4e361068fd71952985920934ba910c` |
| `air_bias_held_out_plus_0_5` | 28 | P3 | 5 | none | `6cea3b4d9198f31da8a5c75080bd8a246cccc8dc187cd1bf01f6bcbf5a7c0083` |
| `air_bias_held_out_plus_0_5` | 29 | P4 | 5 | none | `e0b5bf9004b6812e7d39b53e30bef570c3f13e4a6c368ac2bbaea35a6e9ae7f5` |
| `air_bias_held_out_plus_0_5` | 30 | P0 | 6 | none | `3207c7ff9193372f5c3b4fce8cf02b90bcc90dbdbcea5c5a24e31e2b189a0320` |
| `air_bias_held_out_plus_0_5` | 31 | P1 | 6 | none | `119a5a87feb9449bc8f32aea1dc1020a223e58bdbabdf79ba9e9db14062bcbd6` |
| `air_bias_held_out_plus_0_5` | 32 | P2 | 6 | none | `3a6fb546a57a17bf0a0c4dae2d6d6d256232895908036a6e7e3f6f2af4dccd13` |
| `air_bias_held_out_plus_0_5` | 33 | P3 | 6 | none | `bf6bcd711993e1708462279f30ae2407785b805d48a73c6822ecd7e2986b73f0` |
| `air_bias_held_out_plus_0_5` | 34 | P4 | 6 | none | `c699b84c59909c76d85487a91a1ad5279b5f94b991dcaa226e7dee9f8c2889c5` |
| `air_bias_held_out_plus_0_5` | 35 | P0 | 7 | none | `da0a604bb865b93aa03f76028d196f646028234b23286ef18ad30da47ac2da87` |
| `air_bias_held_out_plus_0_5` | 36 | P1 | 7 | none | `32ddbefcbbddffe1c0b3d5c1006cc3f8f190c30b9188a3107128b288c9be9887` |
| `air_bias_held_out_plus_0_5` | 37 | P2 | 7 | none | `07f8b7aa183597ff53a6b78022dad4cd9b628bc58b114f02ee30835a6f7ef9a3` |
| `air_bias_held_out_plus_0_5` | 38 | P3 | 7 | none | `ffd300bdc9f918b6a213db3274a58f277d11040a32fbb062717cb35acfd32382` |
| `air_bias_held_out_plus_0_5` | 39 | P4 | 7 | none | `44b9f28c1bd19fab3bc637be4040cc89950fa85adc96a046b053ea31ebe58943` |
| `air_bias_held_out_plus_0_5` | 40 | P0 | 8 | none | `36086ddcec9f7c65e44b0206339b37d55f3aa89ec24883450b0cbce0197020ec` |
| `air_bias_held_out_plus_0_5` | 41 | P1 | 8 | none | `c8e902b63da6721be2c72e9e913f02f37b0abd9db1a1716d69dda64cc25bf7e3` |
| `air_bias_held_out_plus_0_5` | 42 | P2 | 8 | none | `5298f7772bc64a02ec574a923b8e60bb5a4e1e96519206d80528cca106c8581b` |
| `air_bias_held_out_plus_0_5` | 43 | P3 | 8 | none | `9f037d7f379a2ca553ab0ce8156842b759008f9b38b96c8c52d75e043b59cba6` |
| `air_bias_held_out_plus_0_5` | 44 | P4 | 8 | none | `df5b5d7afb9ded0edf7e6e455efa26c19c80c55fe8876c2f8f5c3be47334b636` |
| `air_bias_held_out_plus_0_5` | 45 | P0 | 9 | none | `47af035af63c00836b205c77505fe2e4245c6495b3394fd31f1ca40c4ce01084` |
| `air_bias_held_out_plus_0_5` | 46 | P1 | 9 | none | `c095dc89f95a14002cf2ab2f0a3d02223745dee51f2c20fc59aca0adeb0ae44e` |
| `air_bias_held_out_plus_0_5` | 47 | P2 | 9 | none | `e3680182826267c65ceb98909ae0304712f0df7c5d22071bd79b88ff0954586b` |
| `air_bias_held_out_plus_0_5` | 48 | P3 | 9 | none | `a60514b2151bbe2ded36951ff5beab8867d5b86db1e9dcf2ab920a6c326effdd` |
| `air_bias_held_out_plus_0_5` | 49 | P4 | 9 | none | `fea97cdaac2ed430aee1517a98055d9e7f59e6c1ade57ff4ef58596cfbc7a9ca` |
| `learning_held_out_plus_0_5` | 0 | P5 | 0 | 0 | `511749dd73aa9d85b2d78e58d6b9c6ce1967d7238c6906374c7b959aca3374ec` |
| `learning_held_out_plus_0_5` | 1 | P5 | 0 | 1 | `b0017888b54258f89157ab839a71202f140a3b76df1bc222176605224125efd8` |
| `learning_held_out_plus_0_5` | 2 | P5 | 0 | 2 | `773fe86366fb3c88d92e679dcfe98e12e98a85bd03955a9548a2b73845792bc1` |
| `learning_held_out_plus_0_5` | 3 | P5 | 1 | 0 | `49582f23c35a37924edd31767acacfdd60c9d58371c92f57cfd5e8444db70e2e` |
| `learning_held_out_plus_0_5` | 4 | P5 | 1 | 1 | `f7258d6eb3f32431061e6393d9ec8de44429275e0dc251bfb68fa87ceccdbc18` |
| `learning_held_out_plus_0_5` | 5 | P5 | 1 | 2 | `06eb0457b501f70f267544f50d2dd66905981dea164a54ffeeb92461b89f2aa6` |
| `learning_held_out_plus_0_5` | 6 | P5 | 2 | 0 | `78cbd27122340fb99c8a6dc9899264e3076e0ee5236299ef9751ae535f7e98e5` |
| `learning_held_out_plus_0_5` | 7 | P5 | 2 | 1 | `668bb9a0df1940e1ad7abd9a5fa10b5e20d6458ebe42b9c543dcc5d80fde6aae` |
| `learning_held_out_plus_0_5` | 8 | P5 | 2 | 2 | `e684a57b653729855278a2d735ba879794d93448d7fb198b12ea12b8c5f7239d` |
| `learning_held_out_plus_0_5` | 9 | P5 | 3 | 0 | `48cb766530b99531cd2e56f318fec339fb3ee633aad2ec44f69b349c38aa4b53` |
| `learning_held_out_plus_0_5` | 10 | P5 | 3 | 1 | `5213ad8720fc1fe063141135615f97cb95e974394a830f0a790948171b873f44` |
| `learning_held_out_plus_0_5` | 11 | P5 | 3 | 2 | `e83a1891352e556c531798ad1bc849a62d6011fce097d231e58078740fa5bcf1` |
| `learning_held_out_plus_0_5` | 12 | P5 | 4 | 0 | `328dbc2eae66c236840f48404f48d1b22cd52b51e6aeaa9fbd31df3f2e8aa354` |
| `learning_held_out_plus_0_5` | 13 | P5 | 4 | 1 | `56df02dae30630b5acbd8e3af18c5f5e822722490e84767d01edfe97690be98c` |
| `learning_held_out_plus_0_5` | 14 | P5 | 4 | 2 | `7d38f13924d1d42ff896231fc0f488809049f37153169a331d3037197e7facd6` |
| `learning_held_out_plus_0_5` | 15 | P5 | 5 | 0 | `7414746a15bf597accbc553584889f0b192b58bfae5def0cd43db507ed531d33` |
| `learning_held_out_plus_0_5` | 16 | P5 | 5 | 1 | `0a10579c4f932fc2017b4c1f744758ed1457489dcac4d15d4212672620251dfe` |
| `learning_held_out_plus_0_5` | 17 | P5 | 5 | 2 | `5488fd6332049d20b9edb86bddd1a95b46ff9bb48b22cf4853296e026ce31c81` |
| `learning_held_out_plus_0_5` | 18 | P5 | 6 | 0 | `a8a46b970953c672af7c3c086f98058a520b703f2177a697a8be3f94c6b2e23a` |
| `learning_held_out_plus_0_5` | 19 | P5 | 6 | 1 | `272f1a00597b911fcbf0c6b9b46e3914c950b1a0e5d63b3469dd381ba6a4ed43` |
| `learning_held_out_plus_0_5` | 20 | P5 | 6 | 2 | `5cc3cc7c1753a99e70e8a7e617f79e1cfb0d9bc39bddbc9c91e4efca2bc9fb69` |
| `learning_held_out_plus_0_5` | 21 | P5 | 7 | 0 | `f056114dfebe52426f59ec47f437da01004136a02e0cc3ae861d2f892d3e588e` |
| `learning_held_out_plus_0_5` | 22 | P5 | 7 | 1 | `0bb73eeb1fa55883bff3576777698308207e1d297b557d099b2339f0ff875ca6` |
| `learning_held_out_plus_0_5` | 23 | P5 | 7 | 2 | `3d91002d016c2cda16859d4a40e612e001f63fdae1a6e5e74c8901e33569da8f` |
| `learning_held_out_plus_0_5` | 24 | P5 | 8 | 0 | `f2f99be908be3da3a0679e90edcf30d98b259ed9ce14ba7e984a7d4ce52fbd54` |
| `learning_held_out_plus_0_5` | 25 | P5 | 8 | 1 | `aa752852ec6282b7ba28051b026e48542927bdcd251568063500f001ec7d2d4e` |
| `learning_held_out_plus_0_5` | 26 | P5 | 8 | 2 | `97547945c4fa99a9f2148126a1093b1257bd42deea8fd8f5a81de7e05adc5d52` |
| `learning_held_out_plus_0_5` | 27 | P5 | 9 | 0 | `f28951450c592c3b584d5f7f74e09062c1a61a5082f14e2766c86cb7429061e2` |
| `learning_held_out_plus_0_5` | 28 | P5 | 9 | 1 | `3e0ac528af8ed4875faad1eeb8072657a1d7f697db327635a4f79fc50f295532` |
| `learning_held_out_plus_0_5` | 29 | P5 | 9 | 2 | `a05bbadf8de186ad8885e43abd367275b53e75e706b73e11c27c8b20d77203c6` |

## Experiments and software

| Experiment | File SHA-256 | Reference | Episodes | Decisions | Their time (s) |
| --- | --- | --- | --- | --- | --- |
| `air_bias_held_out_plus_0_5` | `76286afa702c3f618b17b5ece840af86ffc5414b06563a5048d23e38b5fbb169` | none | 50 | 342720 | 20.27 |
| `learning_held_out_plus_0_5` | `1a16185a7af7316b49210f078f197d635af255fd4408381b9a0c87a240d04d5b` | none | 30 | 60480 | 9.162 |

`air_bias_held_out_plus_0_5` ran with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf; scored with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf.

`learning_held_out_plus_0_5` ran with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit cc8cc214; scored with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit cc8cc214.

The runner records no wall time for an experiment: the decisions' time is the policies' own, on the runner's timer.
