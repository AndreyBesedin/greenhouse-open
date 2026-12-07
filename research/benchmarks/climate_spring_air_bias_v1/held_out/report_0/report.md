# Benchmark `climate-spring-air-bias-0`, version 1: a report

- **Benchmark:** `climate-spring-air-bias-0` version 1, SHA-256 `8cdfcbf3ef854fd075f1afe1e0f2a6ee6266657b2c7c123c25a35d8f320f26b7`.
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

## Measures compared

### `actions-by-status` v1, of `cancelled` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `executed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 1033 | 1073 | 1105 | 1034 | 1007 | 852 | 914 | 655 | 769 | 996 | 943.8 |
| P2 | 4608 | 5780 | 5466 | 4645 | 4405 | 4818 | 5146 | 4424 | 4536 | 5324 | 4915 |
| P3 | 8713 | 9838 | 9355 | 7650 | 8421 | 1.067e+04 | 1.016e+04 | 8935 | 1.056e+04 | 9958 | 9426 |
| P4 | 1.011e+04 | 1.116e+04 | 1.062e+04 | 9198 | 9615 | 1.192e+04 | 1.163e+04 | 1.061e+04 | 1.153e+04 | 1.142e+04 | 1.078e+04 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -8713 | -9838 | -9355 | -7650 | -8421 | -1.067e+04 | -1.016e+04 | -8935 | -1.056e+04 | -9958 | -9426 | -9980 to -8824 | 10 |
| P1 | -7680 | -8765 | -8250 | -6616 | -7414 | -9820 | -9248 | -8280 | -9786 | -8962 | -8482 | -9068 to -7854 | 10 |
| P2 | -4105 | -4058 | -3889 | -3005 | -4016 | -5854 | -5016 | -4511 | -6019 | -4634 | -4511 | -5060 to -3984 | 10 |
| P4 | 1399 | 1317 | 1260 | 1548 | 1194 | 1253 | 1466 | 1675 | 978 | 1462 | 1355 | 1236 to 1467 | 10 |

### `actions-by-status` v1, of `failed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `late` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `missed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `refused` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `superseded` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `actions-by-status` v1, of `unconfirmed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `decision-time-largest` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 1.529e-05 | 2.089e-05 | 1.423e-05 | 1.496e-05 | 8.6e-06 | 9.559e-06 | 1.599e-05 | 1.061e-05 | 8.865e-06 | 1.445e-05 | 1.334e-05 |
| P1 | 0.0001153 | 0.0001353 | 0.0001534 | 0.0001283 | 8.68e-05 | 0.000101 | 0.0001069 | 0.0001303 | 8.023e-05 | 8.091e-05 | 0.0001118 |
| P2 | 0.000153 | 0.00016 | 0.0001842 | 0.000135 | 0.000132 | 9.833e-05 | 0.0002181 | 0.0001255 | 0.0001223 | 0.0001141 | 0.0001442 |
| P3 | 0.0001733 | 0.0001727 | 0.0001869 | 0.0001559 | 0.0001145 | 0.0001541 | 0.0001246 | 0.0001472 | 0.0001464 | 0.0001998 | 0.0001575 |
| P4 | 0.0002348 | 0.0001539 | 0.0003395 | 0.0004924 | 0.0001901 | 0.000226 | 0.0002135 | 0.0002092 | 0.0003866 | 0.0003302 | 0.0002776 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -0.000158 | -0.0001518 | -0.0001727 | -0.0001409 | -0.0001059 | -0.0001446 | -0.0001086 | -0.0001366 | -0.0001375 | -0.0001853 | -0.0001442 | -0.0001589 to -0.0001295 | 10 |
| P1 | -5.796e-05 | -3.748e-05 | -3.352e-05 | -2.761e-05 | -2.767e-05 | -5.314e-05 | -1.765e-05 | -1.696e-05 | -6.616e-05 | -0.0001189 | -4.57e-05 | -6.559e-05 to -3.017e-05 | 10 |
| P2 | -2.028e-05 | -1.274e-05 | -2.771e-06 | -2.089e-05 | 1.753e-05 | -5.579e-05 | 9.349e-05 | -2.171e-05 | -2.411e-05 | -8.564e-05 | -1.329e-05 | -3.919e-05 to 1.559e-05 | 10 |
| P4 | 6.151e-05 | -1.886e-05 | 0.0001525 | 0.0003365 | 7.566e-05 | 7.19e-05 | 8.892e-05 | 6.202e-05 | 0.0002402 | 0.0001305 | 0.0001201 | 6.578e-05 to 0.0001852 | 10 |

### `decision-time-median` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 6.134e-06 | 6.249e-06 | 3.463e-06 | 6.763e-06 | 3.682e-06 | 3.58e-06 | 3.55e-06 | 3.766e-06 | 3.614e-06 | 6.647e-06 | 4.745e-06 |
| P1 | 3.829e-05 | 3.935e-05 | 4.128e-05 | 2.636e-05 | 2.146e-05 | 8.521e-06 | 9.12e-06 | 1.364e-05 | 8.605e-06 | 1.147e-05 | 2.181e-05 |
| P2 | 3.872e-05 | 3.981e-05 | 3.828e-05 | 2.761e-05 | 3.547e-05 | 2.522e-05 | 3.83e-05 | 2.585e-05 | 2.657e-05 | 2.59e-05 | 3.217e-05 |
| P3 | 8.395e-05 | 8.302e-05 | 6.035e-05 | 5.544e-05 | 5.583e-05 | 8.85e-05 | 5.769e-05 | 5.729e-05 | 5.89e-05 | 6.017e-05 | 6.611e-05 |
| P4 | 0.0001139 | 7.914e-05 | 0.000108 | 0.0001124 | 8.469e-05 | 8.299e-05 | 0.0001092 | 7.95e-05 | 8.414e-05 | 8.387e-05 | 9.379e-05 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -7.782e-05 | -7.677e-05 | -5.689e-05 | -4.868e-05 | -5.214e-05 | -8.492e-05 | -5.414e-05 | -5.352e-05 | -5.529e-05 | -5.353e-05 | -6.137e-05 | -6.955e-05 to -5.415e-05 | 10 |
| P1 | -4.566e-05 | -4.367e-05 | -1.907e-05 | -2.908e-05 | -3.436e-05 | -7.997e-05 | -4.857e-05 | -4.366e-05 | -5.03e-05 | -4.871e-05 | -4.431e-05 | -5.398e-05 to -3.552e-05 | 10 |
| P2 | -4.523e-05 | -4.321e-05 | -2.207e-05 | -2.783e-05 | -2.036e-05 | -6.328e-05 | -1.939e-05 | -3.144e-05 | -3.233e-05 | -3.428e-05 | -3.394e-05 | -4.245e-05 to -2.678e-05 | 10 |
| P4 | 2.998e-05 | -3.88e-06 | 4.769e-05 | 5.698e-05 | 2.887e-05 | -5.501e-06 | 5.148e-05 | 2.221e-05 | 2.524e-05 | 2.37e-05 | 2.768e-05 | 1.521e-05 to 3.954e-05 | 10 |

### `decisions-skipped` v1 (decisions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `fan_left` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 | 2.525 to 4.242 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `fan_right` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 | 2.525 to 4.242 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `heater` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 6 | 6.931 | 6.833 | 7 | 6.028 | 5.278 | 5.278 | 3.833 | 4.528 | 6.444 | 5.815 |
| P2 | 5.511 | 7.428 | 7.322 | 7.4 | 5.819 | 4.722 | 4.983 | 3.469 | 3.947 | 6.736 | 5.734 |
| P3 | 6.736 | 8.719 | 8.557 | 8.662 | 7.034 | 5.896 | 6.113 | 4.562 | 5.052 | 7.968 | 6.93 |
| P4 | 6.092 | 8.128 | 8.023 | 7.942 | 6.41 | 5.275 | 5.51 | 3.958 | 4.466 | 7.278 | 6.308 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -6.736 | -8.719 | -8.557 | -8.662 | -7.034 | -5.896 | -6.113 | -4.562 | -5.052 | -7.968 | -6.93 | -7.812 to -6.028 | 10 |
| P1 | -0.7358 | -1.789 | -1.724 | -1.662 | -1.006 | -0.6183 | -0.8353 | -0.7287 | -0.5246 | -1.523 | -1.115 | -1.418 to -0.8271 | 10 |
| P2 | -1.225 | -1.292 | -1.235 | -1.263 | -1.214 | -1.174 | -1.13 | -1.093 | -1.105 | -1.231 | -1.196 | -1.234 to -1.155 | 10 |
| P4 | -0.6442 | -0.5914 | -0.5347 | -0.7208 | -0.6233 | -0.6214 | -0.6033 | -0.6042 | -0.5868 | -0.6893 | -0.6219 | -0.6542 to -0.5922 | 10 |

### `device-level-hours` v1, of `roof_vent_1` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 |
| P3 | 1.666 | 1.262 | 1.046 | 0.4717 | 1.482 | 2.787 | 2.58 | 2.321 | 3.324 | 1.483 | 1.842 |
| P4 | 2.621 | 1.994 | 1.658 | 0.8949 | 2.353 | 4.217 | 3.917 | 3.858 | 5.001 | 2.318 | 2.883 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.429 | 1.102 | 0.9211 | 0.7089 | 1.287 | 1.966 | 1.931 | 2.46 | 2.306 | 1.239 | 1.535 | 1.19 to 1.895 | 10 |
| P4 | 0.9551 | 0.7319 | 0.6121 | 0.4232 | 0.8715 | 1.43 | 1.336 | 1.537 | 1.677 | 0.8349 | 1.041 | 0.7921 to 1.294 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

### `device-level-hours` v1, of `roof_vent_2` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 |
| P3 | 1.666 | 1.262 | 1.046 | 0.4717 | 1.482 | 2.787 | 2.58 | 2.321 | 3.324 | 1.483 | 1.842 |
| P4 | 2.621 | 1.994 | 1.658 | 0.8949 | 2.353 | 4.217 | 3.917 | 3.858 | 5.001 | 2.318 | 2.883 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.429 | 1.102 | 0.9211 | 0.7089 | 1.287 | 1.966 | 1.931 | 2.46 | 2.306 | 1.239 | 1.535 | 1.19 to 1.895 | 10 |
| P4 | 0.9551 | 0.7319 | 0.6121 | 0.4232 | 0.8715 | 1.43 | 1.336 | 1.537 | 1.677 | 0.8349 | 1.041 | 0.7921 to 1.294 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

### `device-level-hours` v1, of `roof_vent_3` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 3.094 | 2.364 | 1.967 | 1.181 | 2.769 | 4.753 | 4.511 | 4.781 | 5.631 | 2.722 | 3.377 |
| P3 | 1.666 | 1.262 | 1.046 | 0.4717 | 1.482 | 2.787 | 2.58 | 2.321 | 3.324 | 1.483 | 1.842 |
| P4 | 2.621 | 1.994 | 1.658 | 0.8949 | 2.353 | 4.217 | 3.917 | 3.858 | 5.001 | 2.318 | 2.883 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 1.429 | 1.102 | 0.9211 | 0.7089 | 1.287 | 1.966 | 1.931 | 2.46 | 2.306 | 1.239 | 1.535 | 1.19 to 1.895 | 10 |
| P4 | 0.9551 | 0.7319 | 0.6121 | 0.4232 | 0.8715 | 1.43 | 1.336 | 1.537 | 1.677 | 0.8349 | 1.041 | 0.7921 to 1.294 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

### `device-switches` v1, of `fan_left` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 | 76.1 to 86.8 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-switches` v1, of `fan_right` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 | 76.1 to 86.8 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-switches` v1, of `heater` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 144 | 153 | 159.2 | 150.2 | 142.7 | 126.7 | 126.7 | 91.83 | 108.5 | 146 | 134.9 |
| P2 | 310 | 340.7 | 360.2 | 342.3 | 318 | 274.7 | 288 | 221.3 | 245.5 | 324.8 | 302.6 |
| P3 | 618.8 | 725.5 | 752.5 | 712.7 | 663.3 | 598.8 | 633.5 | 618.2 | 602.2 | 681 | 660.6 |
| P4 | 594 | 697.7 | 767.3 | 702.5 | 653.2 | 581.5 | 623.3 | 578 | 571 | 642.7 | 641.1 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -618.8 | -725.5 | -752.5 | -712.7 | -663.3 | -598.8 | -633.5 | -618.2 | -602.2 | -681 | -660.6 | -694.2 to -629.7 | 10 |
| P1 | -474.8 | -572.5 | -593.3 | -562.5 | -520.7 | -472.2 | -506.8 | -526.3 | -493.7 | -535 | -525.8 | -550.3 to -502.6 | 10 |
| P2 | -308.8 | -384.8 | -392.3 | -370.3 | -345.3 | -324.2 | -345.5 | -396.8 | -356.7 | -356.2 | -358.1 | -374.7 to -341.3 | 10 |
| P4 | -24.83 | -27.83 | 14.83 | -10.17 | -10.17 | -17.33 | -10.17 | -40.17 | -31.17 | -38.33 | -19.53 | -28.72 to -9.45 | 10 |

### `device-switches` v1, of `roof_vent_1` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 |
| P3 | 232 | 229.2 | 185.2 | 128.2 | 206.8 | 301 | 282.8 | 226.5 | 293.7 | 236 | 232.1 |
| P4 | 315.5 | 299.5 | 237.7 | 208.5 | 268.8 | 378.7 | 354.2 | 309.5 | 344 | 318.5 | 303.5 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -154 | -132.8 | -106.2 | -60.83 | -136.2 | -214 | -195.8 | -150.2 | -213.7 | -144 | -150.8 | -178.2 to -122.2 | 10 |
| P4 | 83.5 | 70.33 | 52.5 | 80.33 | 62 | 77.67 | 71.33 | 83 | 50.33 | 82.5 | 71.35 | 63.68 to 78.38 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

### `device-switches` v1, of `roof_vent_2` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 |
| P3 | 232 | 229.2 | 185.2 | 128.2 | 206.8 | 301 | 282.8 | 226.5 | 293.7 | 236 | 232.1 |
| P4 | 315.5 | 299.5 | 237.7 | 208.5 | 268.8 | 378.7 | 354.2 | 309.5 | 344 | 318.5 | 303.5 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -154 | -132.8 | -106.2 | -60.83 | -136.2 | -214 | -195.8 | -150.2 | -213.7 | -144 | -150.8 | -178.2 to -122.2 | 10 |
| P4 | 83.5 | 70.33 | 52.5 | 80.33 | 62 | 77.67 | 71.33 | 83 | 50.33 | 82.5 | 71.35 | 63.68 to 78.38 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

### `device-switches` v1, of `roof_vent_3` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 78 | 96.33 | 79 | 67.33 | 70.67 | 87 | 87 | 76.33 | 80 | 92 | 81.37 |
| P3 | 232 | 229.2 | 185.2 | 128.2 | 206.8 | 301 | 282.8 | 226.5 | 293.7 | 236 | 232.1 |
| P4 | 315.5 | 299.5 | 237.7 | 208.5 | 268.8 | 378.7 | 354.2 | 309.5 | 344 | 318.5 | 303.5 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -154 | -132.8 | -106.2 | -60.83 | -136.2 | -214 | -195.8 | -150.2 | -213.7 | -144 | -150.8 | -178.2 to -122.2 | 10 |
| P4 | 83.5 | 70.33 | 52.5 | 80.33 | 62 | 77.67 | 71.33 | 83 | 50.33 | 82.5 | 71.35 | 63.68 to 78.38 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

### `heat-given` v1 (MJ m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 33.75 | 38.98 | 38.44 | 39.38 | 33.91 | 29.69 | 29.69 | 21.56 | 25.47 | 36.25 | 32.71 |
| P2 | 31 | 41.78 | 41.19 | 41.62 | 32.73 | 26.56 | 28.03 | 19.52 | 22.2 | 37.89 | 32.25 |
| P3 | 37.89 | 49.05 | 48.14 | 48.73 | 39.56 | 33.17 | 34.39 | 25.66 | 28.42 | 44.82 | 38.98 |
| P4 | 34.27 | 45.72 | 45.13 | 44.67 | 36.06 | 29.67 | 30.99 | 22.26 | 25.12 | 40.94 | 35.48 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -37.89 | -49.05 | -48.14 | -48.73 | -39.56 | -33.17 | -34.39 | -25.66 | -28.42 | -44.82 | -38.98 | -43.94 to -33.91 | 10 |
| P1 | -4.139 | -10.06 | -9.698 | -9.352 | -5.658 | -3.478 | -4.698 | -4.099 | -2.951 | -8.567 | -6.27 | -7.979 to -4.652 | 10 |
| P2 | -6.889 | -7.266 | -6.948 | -7.102 | -6.83 | -6.603 | -6.355 | -6.146 | -6.216 | -6.927 | -6.728 | -6.944 to -6.497 | 10 |
| P4 | -3.623 | -3.327 | -3.008 | -4.055 | -3.506 | -3.495 | -3.394 | -3.398 | -3.301 | -3.877 | -3.498 | -3.68 to -3.331 | 10 |

### `hours-humidity-above-limit` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 15.08 | 15.12 | 18.22 | 15.4 | 18.52 | 18.5 | 16.28 | 16.4 | 17.1 | 17.03 | 16.77 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 15.08 | 15.12 | 18.22 | 15.4 | 18.52 | 18.5 | 16.28 | 16.4 | 17.1 | 17.03 | 16.77 | 15.99 to 17.56 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `hours-temperature-outside-band-by-day` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 43.15 | 48.75 | 46.58 | 36.08 | 42.73 | 47.83 | 48.73 | 38.8 | 47.17 | 44.72 | 44.45 |
| P1 | 38.48 | 43.05 | 40.48 | 30.78 | 37.62 | 44.02 | 44.67 | 35.38 | 43.83 | 40.5 | 39.88 |
| P2 | 3.617 | 5.633 | 6.383 | 4.817 | 4.583 | 6.8 | 6.05 | 7.667 | 10.65 | 4.3 | 6.05 |
| P3 | 12.55 | 9.4 | 9.517 | 3.783 | 12.92 | 20.95 | 20.03 | 16.37 | 24.23 | 10.58 | 14.03 |
| P4 | 11.02 | 10.75 | 11.47 | 11.17 | 11 | 13.97 | 13.03 | 14.97 | 17.65 | 11.05 | 12.61 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 30.6 | 39.35 | 37.07 | 32.3 | 29.82 | 26.88 | 28.7 | 22.43 | 22.93 | 34.13 | 30.42 | 27.2 to 33.76 | 10 |
| P1 | 25.93 | 33.65 | 30.97 | 27 | 24.7 | 23.07 | 24.63 | 19.02 | 19.6 | 29.92 | 25.85 | 23.09 to 28.69 | 10 |
| P2 | -8.933 | -3.767 | -3.133 | 1.033 | -8.333 | -14.15 | -13.98 | -8.7 | -13.58 | -6.283 | -7.983 | -10.85 to -4.892 | 10 |
| P4 | -1.533 | 1.35 | 1.95 | 7.383 | -1.917 | -6.983 | -7 | -1.4 | -6.583 | 0.4667 | -1.427 | -4.007 to 1.387 | 10 |

### `hours-temperature-outside-band-by-night` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 68.32 | 69.72 | 70.05 | 70.55 | 68.53 | 66.97 | 67.38 | 61.37 | 65.82 | 69.67 | 67.84 |
| P1 | 28.13 | 34.28 | 33.83 | 32.25 | 31.68 | 29.23 | 30.92 | 31.17 | 31.6 | 33.27 | 31.64 |
| P2 | 19.4 | 22.85 | 21.13 | 23.25 | 18.65 | 16.68 | 16.58 | 12.4 | 14.5 | 20.88 | 18.63 |
| P3 | 2.133 | 1.367 | 1.267 | 1.283 | 1.767 | 2.6 | 2.3 | 2.883 | 3.333 | 1.583 | 2.052 |
| P4 | 0.7333 | 1.767 | 1.633 | 1.717 | 0.6667 | 0.45 | 0.4833 | 0.9333 | 1.017 | 1.667 | 1.107 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 66.18 | 68.35 | 68.78 | 69.27 | 66.77 | 64.37 | 65.08 | 58.48 | 62.48 | 68.08 | 65.78 | 63.68 to 67.58 | 10 |
| P1 | 26 | 32.92 | 32.57 | 30.97 | 29.92 | 26.63 | 28.62 | 28.28 | 28.27 | 31.68 | 29.59 | 28.19 to 31 | 10 |
| P2 | 17.27 | 21.48 | 19.87 | 21.97 | 16.88 | 14.08 | 14.28 | 9.517 | 11.17 | 19.3 | 16.58 | 14.01 to 19.01 | 10 |
| P4 | -1.4 | 0.4 | 0.3667 | 0.4333 | -1.1 | -2.15 | -1.817 | -1.95 | -2.317 | 0.08333 | -0.945 | -1.608 to -0.2633 | 10 |

### `humidity-above-limit` v1 (%·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 27.54 | 35.94 | 31.79 | 18.34 | 35.69 | 33.31 | 25.58 | 32.58 | 26.1 | 34.45 | 30.13 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 27.54 | 35.94 | 31.79 | 18.34 | 35.69 | 33.31 | 25.58 | 32.58 | 26.1 | 34.45 | 30.13 | 26.62 to 33.18 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `priced-score` v1 (currency m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 18.81 | 24.92 | 23.81 | 23.12 | 19.25 | 17.98 | 18.3 | 11.96 | 15.83 | 23.06 | 19.7 |
| P1 | 5.186 | 6.269 | 5.78 | 4.461 | 5.406 | 6.891 | 6.85 | 5.422 | 7.577 | 6.17 | 6.001 |
| P2 | 1.309 | 1.863 | 1.752 | 1.828 | 1.347 | 1.151 | 1.157 | 0.8383 | 1.108 | 1.614 | 1.397 |
| P3 | 1.14 | 1.343 | 1.331 | 1.292 | 1.156 | 1.226 | 1.199 | 1.026 | 1.345 | 1.277 | 1.234 |
| P4 | 1.1 | 1.461 | 1.474 | 1.444 | 1.165 | 1.041 | 1.052 | 0.8722 | 1.085 | 1.321 | 1.201 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 17.67 | 23.58 | 22.48 | 21.82 | 18.09 | 16.76 | 17.1 | 10.94 | 14.48 | 21.78 | 18.47 | 16.09 to 20.74 | 10 |
| P1 | 4.046 | 4.926 | 4.449 | 3.169 | 4.25 | 5.665 | 5.651 | 4.396 | 6.232 | 4.893 | 4.767 | 4.235 to 5.299 | 10 |
| P2 | 0.1689 | 0.5196 | 0.4207 | 0.5357 | 0.191 | -0.0758 | -0.04225 | -0.1882 | -0.237 | 0.3369 | 0.163 | -0.007395 to 0.3322 | 10 |
| P4 | -0.03959 | 0.1176 | 0.1422 | 0.1514 | 0.008308 | -0.1848 | -0.1475 | -0.1543 | -0.2596 | 0.04398 | -0.03224 | -0.1201 to 0.0545 | 10 |

### `temperature-outside-band-by-day` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 176.3 | 208.2 | 201.4 | 147.1 | 182.2 | 218.7 | 220.5 | 158.1 | 231.2 | 190.9 | 193.5 |
| P1 | 111.4 | 107.5 | 98.76 | 52.04 | 108.4 | 170.2 | 164.4 | 120.5 | 191.3 | 114.4 | 123.9 |
| P2 | 2.618 | 4.649 | 4.631 | 3.881 | 3.229 | 4.829 | 4.015 | 5.258 | 10.27 | 3.101 | 4.648 |
| P3 | 5.498 | 3.222 | 3.621 | 1.868 | 4.84 | 11.94 | 10.09 | 10.67 | 18.51 | 4.452 | 7.471 |
| P4 | 7.934 | 10.11 | 11.01 | 10.43 | 8.479 | 9.785 | 9.054 | 9.982 | 14.77 | 9.398 | 10.09 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 170.8 | 205 | 197.8 | 145.3 | 177.3 | 206.7 | 210.4 | 147.5 | 212.7 | 186.4 | 186 | 170.3 to 199.8 | 10 |
| P1 | 105.9 | 104.3 | 95.14 | 50.18 | 103.5 | 158.3 | 154.3 | 109.8 | 172.8 | 110 | 116.4 | 94.88 to 137.6 | 10 |
| P2 | -2.88 | 1.427 | 1.01 | 2.012 | -1.612 | -7.107 | -6.077 | -5.411 | -8.237 | -1.351 | -2.822 | -5.004 to -0.6382 | 10 |
| P4 | 2.436 | 6.884 | 7.386 | 8.56 | 3.639 | -2.15 | -1.037 | -0.6872 | -3.733 | 4.946 | 2.624 | 0.06108 to 5.185 | 10 |

### `temperature-outside-band-by-night` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 446 | 616.6 | 587 | 620.3 | 453.5 | 375.2 | 385.2 | 235.3 | 292 | 572.1 | 458.3 |
| P1 | 33.27 | 68.85 | 61.78 | 63.74 | 43.5 | 34.64 | 39.11 | 42.26 | 39.94 | 60.95 | 48.8 |
| P2 | 15.09 | 22.51 | 19.34 | 22.25 | 14.32 | 11.32 | 11.12 | 6.369 | 8.104 | 19.02 | 14.94 |
| P3 | 0.8238 | 0.5466 | 0.5154 | 0.4739 | 0.6295 | 1.216 | 1.137 | 2.093 | 2.57 | 0.6524 | 1.066 |
| P4 | 0.09774 | 0.362 | 0.3854 | 0.3492 | 0.199 | 0.1266 | 0.09421 | 0.4776 | 0.4078 | 0.4139 | 0.2913 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 445.2 | 616 | 586.5 | 619.8 | 452.8 | 374 | 384.1 | 233.2 | 289.4 | 571.4 | 457.3 | 375.7 to 536.8 | 10 |
| P1 | 32.45 | 68.31 | 61.26 | 63.26 | 42.87 | 33.42 | 37.97 | 40.16 | 37.37 | 60.29 | 47.74 | 39.85 to 56.15 | 10 |
| P2 | 14.27 | 21.97 | 18.82 | 21.78 | 13.69 | 10.1 | 9.981 | 4.276 | 5.534 | 18.37 | 13.88 | 10.1 to 17.57 | 10 |
| P4 | -0.726 | -0.1846 | -0.13 | -0.1248 | -0.4305 | -1.089 | -1.042 | -1.616 | -2.162 | -0.2384 | -0.7743 | -1.219 to -0.3905 | 10 |

## Feasibility

An episode meets a constraint when how far outside its bounds it went, integrated, is within the benchmark's tolerance. Each episode that does not is named here, and kept in every other table.

### `air-temperature-by-day`: `temperature-outside-band-by-day` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 9 | 1 | 0 |
| P3 | 6 | 4 | 0 |
| P4 | 0 | 10 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_0` (condition 0, seed none), 176.3 K·h
- P0: episode 5 of `air_bias_held_out_0` (condition 1, seed none), 208.2 K·h
- P0: episode 10 of `air_bias_held_out_0` (condition 2, seed none), 201.4 K·h
- P0: episode 15 of `air_bias_held_out_0` (condition 3, seed none), 147.1 K·h
- P0: episode 20 of `air_bias_held_out_0` (condition 4, seed none), 182.2 K·h
- P0: episode 25 of `air_bias_held_out_0` (condition 5, seed none), 218.7 K·h
- P0: episode 30 of `air_bias_held_out_0` (condition 6, seed none), 220.5 K·h
- P0: episode 35 of `air_bias_held_out_0` (condition 7, seed none), 158.1 K·h
- P0: episode 40 of `air_bias_held_out_0` (condition 8, seed none), 231.2 K·h
- P0: episode 45 of `air_bias_held_out_0` (condition 9, seed none), 190.9 K·h
- P1: episode 1 of `air_bias_held_out_0` (condition 0, seed none), 111.4 K·h
- P1: episode 6 of `air_bias_held_out_0` (condition 1, seed none), 107.5 K·h
- P1: episode 11 of `air_bias_held_out_0` (condition 2, seed none), 98.76 K·h
- P1: episode 16 of `air_bias_held_out_0` (condition 3, seed none), 52.04 K·h
- P1: episode 21 of `air_bias_held_out_0` (condition 4, seed none), 108.4 K·h
- P1: episode 26 of `air_bias_held_out_0` (condition 5, seed none), 170.2 K·h
- P1: episode 31 of `air_bias_held_out_0` (condition 6, seed none), 164.4 K·h
- P1: episode 36 of `air_bias_held_out_0` (condition 7, seed none), 120.5 K·h
- P1: episode 41 of `air_bias_held_out_0` (condition 8, seed none), 191.3 K·h
- P1: episode 46 of `air_bias_held_out_0` (condition 9, seed none), 114.4 K·h
- P2: episode 42 of `air_bias_held_out_0` (condition 8, seed none), 10.27 K·h
- P3: episode 28 of `air_bias_held_out_0` (condition 5, seed none), 11.94 K·h
- P3: episode 33 of `air_bias_held_out_0` (condition 6, seed none), 10.09 K·h
- P3: episode 38 of `air_bias_held_out_0` (condition 7, seed none), 10.67 K·h
- P3: episode 43 of `air_bias_held_out_0` (condition 8, seed none), 18.51 K·h
- P4: episode 4 of `air_bias_held_out_0` (condition 0, seed none), 7.934 K·h
- P4: episode 9 of `air_bias_held_out_0` (condition 1, seed none), 10.11 K·h
- P4: episode 14 of `air_bias_held_out_0` (condition 2, seed none), 11.01 K·h
- P4: episode 19 of `air_bias_held_out_0` (condition 3, seed none), 10.43 K·h
- P4: episode 24 of `air_bias_held_out_0` (condition 4, seed none), 8.479 K·h
- P4: episode 29 of `air_bias_held_out_0` (condition 5, seed none), 9.785 K·h
- P4: episode 34 of `air_bias_held_out_0` (condition 6, seed none), 9.054 K·h
- P4: episode 39 of `air_bias_held_out_0` (condition 7, seed none), 9.982 K·h
- P4: episode 44 of `air_bias_held_out_0` (condition 8, seed none), 14.77 K·h
- P4: episode 49 of `air_bias_held_out_0` (condition 9, seed none), 9.398 K·h

### `air-temperature-by-night`: `temperature-outside-band-by-night` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 0 | 10 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |

Not met:

- P0: episode 0 of `air_bias_held_out_0` (condition 0, seed none), 446 K·h
- P0: episode 5 of `air_bias_held_out_0` (condition 1, seed none), 616.6 K·h
- P0: episode 10 of `air_bias_held_out_0` (condition 2, seed none), 587 K·h
- P0: episode 15 of `air_bias_held_out_0` (condition 3, seed none), 620.3 K·h
- P0: episode 20 of `air_bias_held_out_0` (condition 4, seed none), 453.5 K·h
- P0: episode 25 of `air_bias_held_out_0` (condition 5, seed none), 375.2 K·h
- P0: episode 30 of `air_bias_held_out_0` (condition 6, seed none), 385.2 K·h
- P0: episode 35 of `air_bias_held_out_0` (condition 7, seed none), 235.3 K·h
- P0: episode 40 of `air_bias_held_out_0` (condition 8, seed none), 292 K·h
- P0: episode 45 of `air_bias_held_out_0` (condition 9, seed none), 572.1 K·h
- P1: episode 1 of `air_bias_held_out_0` (condition 0, seed none), 33.27 K·h
- P1: episode 6 of `air_bias_held_out_0` (condition 1, seed none), 68.85 K·h
- P1: episode 11 of `air_bias_held_out_0` (condition 2, seed none), 61.78 K·h
- P1: episode 16 of `air_bias_held_out_0` (condition 3, seed none), 63.74 K·h
- P1: episode 21 of `air_bias_held_out_0` (condition 4, seed none), 43.5 K·h
- P1: episode 26 of `air_bias_held_out_0` (condition 5, seed none), 34.64 K·h
- P1: episode 31 of `air_bias_held_out_0` (condition 6, seed none), 39.11 K·h
- P1: episode 36 of `air_bias_held_out_0` (condition 7, seed none), 42.26 K·h
- P1: episode 41 of `air_bias_held_out_0` (condition 8, seed none), 39.94 K·h
- P1: episode 46 of `air_bias_held_out_0` (condition 9, seed none), 60.95 K·h
- P2: episode 2 of `air_bias_held_out_0` (condition 0, seed none), 15.09 K·h
- P2: episode 7 of `air_bias_held_out_0` (condition 1, seed none), 22.51 K·h
- P2: episode 12 of `air_bias_held_out_0` (condition 2, seed none), 19.34 K·h
- P2: episode 17 of `air_bias_held_out_0` (condition 3, seed none), 22.25 K·h
- P2: episode 22 of `air_bias_held_out_0` (condition 4, seed none), 14.32 K·h
- P2: episode 27 of `air_bias_held_out_0` (condition 5, seed none), 11.32 K·h
- P2: episode 32 of `air_bias_held_out_0` (condition 6, seed none), 11.12 K·h
- P2: episode 37 of `air_bias_held_out_0` (condition 7, seed none), 6.369 K·h
- P2: episode 42 of `air_bias_held_out_0` (condition 8, seed none), 8.104 K·h
- P2: episode 47 of `air_bias_held_out_0` (condition 9, seed none), 19.02 K·h

### `air-humidity`: `humidity-above-limit` v1 within 36 %·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 10 | 0 | 0 |
| P1 | 10 | 0 | 0 |
| P2 | 10 | 0 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |

## Trade-off: heat given against hours outside the band

Each policy's `heat-given` v1 against its hours outside the band, `hours-temperature-outside-band-by-day` v1 and `hours-temperature-outside-band-by-night` v1 summed, each a mean over the conditions. On the front: no other matched policy has as little of both and less of one.

| Policy | Heat given | Hours outside | On the front |
| --- | --- | --- | --- |
| P0 | 0 | 112.3 | yes |
| P1 | 32.71 | 71.52 | no |
| P2 | 32.25 | 24.68 | yes |
| P3 | 38.98 | 16.09 | no |
| P4 | 35.48 | 13.71 | yes |

## Priced ranking

### `priced-score` v1 (currency m⁻²)

Worked out again from the measures it weighs, at the benchmark's prices, its penalty prices (`temperature-by-day-penalty`, `temperature-by-night-penalty`, `humidity-penalty`) at half, as stated and double, and its other prices as stated; each a mean over the conditions, ranked the least first. Its penalties are a convention the benchmark states, not a loss a greenhouse measured; it is shown beside the measures it weighs, never in their place.

| Policy | ×0.5 | ×0.5 rank | ×1 | ×1 rank | ×2 | ×2 rank |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | 9.852 | 5 | 19.7 | 5 | 39.41 | 5 |
| P1 | 3.411 | 4 | 6.001 | 4 | 11.18 | 4 |
| P2 | 1.103 | 2 | 1.397 | 3 | 1.984 | 3 |
| P3 | 1.106 | 3 | 1.234 | 2 | 1.49 | 1 |
| P4 | 1.046 | 1 | 1.201 | 1 | 1.513 | 2 |

The ranking turns on the penalty prices:

- ×0.5: P2 ranks 2, 3 at the stated prices
- ×0.5: P3 ranks 3, 2 at the stated prices
- ×2: P3 ranks 1, 2 at the stated prices
- ×2: P4 ranks 2, 1 at the stated prices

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

## References

None was read.

## Records

| Experiment | Episode | Policy | Condition | Seed | Record SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `air_bias_held_out_0` | 0 | P0 | 0 | none | `61525f15d68679580b2dfe12b92ceed233c41e5c1e969004197089e893c6a843` |
| `air_bias_held_out_0` | 1 | P1 | 0 | none | `87b03c9ddb99f5f71d4a74c392b6c6f5531095c06a6e48188b6622bdf5705eac` |
| `air_bias_held_out_0` | 2 | P2 | 0 | none | `a92dbc2bd01f3da6df9f81d9c6f33879d4c50de9629e27bd12a37d86874bcbf9` |
| `air_bias_held_out_0` | 3 | P3 | 0 | none | `d52fcdd815185753b960a36cf536ab6382af55fd4162187c4650ccd47cdc6659` |
| `air_bias_held_out_0` | 4 | P4 | 0 | none | `1689e521ec4e5ff9f5b41f72d00362cae0c944e5947462c5430ed3c22a5e3805` |
| `air_bias_held_out_0` | 5 | P0 | 1 | none | `da1b4c0a3f8ca8921066b05e04283f1fb92a7f3103fb6183c51ee43791bac727` |
| `air_bias_held_out_0` | 6 | P1 | 1 | none | `8d3af81795008e2e4011e4a7e1a378edfad99da4e190d881e6ad97b418a536f0` |
| `air_bias_held_out_0` | 7 | P2 | 1 | none | `9e4e091780367a79d54b22ad876a2f043fee097ec25a937a8bdb67585d021e46` |
| `air_bias_held_out_0` | 8 | P3 | 1 | none | `23224556e7b3350efede7807baf25279b453deed8feb27bf826e807da804f905` |
| `air_bias_held_out_0` | 9 | P4 | 1 | none | `d73acc54c8e823917b77326b4f96381d5a2498895a2dedfa0bcbb209a9a644f8` |
| `air_bias_held_out_0` | 10 | P0 | 2 | none | `05c8f34155513011a22e447baa9f3f481c296ac9031ec4d8a6bef87a8151c148` |
| `air_bias_held_out_0` | 11 | P1 | 2 | none | `d2462f4e787da96866d32eb4af8e4d2f998cfd240f78172f6156b7e828234cb5` |
| `air_bias_held_out_0` | 12 | P2 | 2 | none | `130e4a23049f0b6152c1af07db96a16aaec6b50959d3e95d5bbb463ccd042132` |
| `air_bias_held_out_0` | 13 | P3 | 2 | none | `78d0df7f9ad43a821c34a10d2ac6c23a33e93f907d50eba6806a5af22d44bf2f` |
| `air_bias_held_out_0` | 14 | P4 | 2 | none | `87f2de9991af83bd9406d7ab5d2cb64872604c6544b201a10471b4e4929cb57f` |
| `air_bias_held_out_0` | 15 | P0 | 3 | none | `bfd4a3fb9f6479a977b42c16824245b83502a3bb4fa147082ae97339e007e8e0` |
| `air_bias_held_out_0` | 16 | P1 | 3 | none | `276746d0e2489615c5dc2ef9bd31f470aff0699082728eb0f7417906de9ad6f2` |
| `air_bias_held_out_0` | 17 | P2 | 3 | none | `7ecfc51e15c25fd52d7663d367873c5c291b95915bf569608893466243252c2a` |
| `air_bias_held_out_0` | 18 | P3 | 3 | none | `518e33d271db50a10ae0b744ac69df5edf8f76fafea69cb6d0690dc8dbfd9316` |
| `air_bias_held_out_0` | 19 | P4 | 3 | none | `cea3b99a07289a66f212e47b0bd9745a032977696fb65f9227ef7218632615f4` |
| `air_bias_held_out_0` | 20 | P0 | 4 | none | `17686369aaf8c9c0fc123e117d9e0e485d422d4a30f15f69a284345a7156211a` |
| `air_bias_held_out_0` | 21 | P1 | 4 | none | `52ea0b76d7949b07d2cb36f3467e2194588ae5dd90b741bededbc6992f1947be` |
| `air_bias_held_out_0` | 22 | P2 | 4 | none | `15d9c1dd70165bcf77d805a2c04681c12157f25431b0ec6b1a23e6aafeeb0c94` |
| `air_bias_held_out_0` | 23 | P3 | 4 | none | `ffc98b4e174b03083ffb8a547f9a5743310ca207554618fa7253ad675f8b3df7` |
| `air_bias_held_out_0` | 24 | P4 | 4 | none | `9e4e339a11c717163062f452e83b054c1352404f9496ee8e50503323a75fa101` |
| `air_bias_held_out_0` | 25 | P0 | 5 | none | `6b837d364a022d288c87b78eea36e75995d976bb3db564b27c6f01a6a1ee420e` |
| `air_bias_held_out_0` | 26 | P1 | 5 | none | `2afb060b634eade3390d97cffed9c54071909e72d2e49d6ef7df194655fcd753` |
| `air_bias_held_out_0` | 27 | P2 | 5 | none | `bc9bb1cba6f0238608235fe8df0670b42e02844b6c4483a00eab44ee9a347dc7` |
| `air_bias_held_out_0` | 28 | P3 | 5 | none | `c485f5e27570c838e74517aa893e011d089315b14e1e7830892233f543629a2f` |
| `air_bias_held_out_0` | 29 | P4 | 5 | none | `fab64653a57673cb6791ae83e8407d482d1f4cc3a44a18ff6be6932c380cd60e` |
| `air_bias_held_out_0` | 30 | P0 | 6 | none | `2393c3ac2526c05708eb527895a6c19ab84d5ed14089f6ea726b41a168c67d29` |
| `air_bias_held_out_0` | 31 | P1 | 6 | none | `03b1f50f2fc2e7d9e839a716e0be7144d12a3f90e5c1c03ac851de5fcf826550` |
| `air_bias_held_out_0` | 32 | P2 | 6 | none | `ec4670b39013d7dfc3245a724ba02217b5adb4dbfa55e09cebcceb3ce2b21f10` |
| `air_bias_held_out_0` | 33 | P3 | 6 | none | `4add66b656dc01383dce57dc79fcc7d76bf4ae4d59693c18b7cde8d77e443560` |
| `air_bias_held_out_0` | 34 | P4 | 6 | none | `42d379f3895c2e9d0309af10d45779e3d3d847db517eef799fa6b83969e716f5` |
| `air_bias_held_out_0` | 35 | P0 | 7 | none | `d6d00e4ce75dc546ed5fbee8cd8170beb11ec3abff93a24e61f88965e929fdb7` |
| `air_bias_held_out_0` | 36 | P1 | 7 | none | `abc0cffd29d3c0acf553f59b602eb36dd8efecefe79d3418c996e32927d386d3` |
| `air_bias_held_out_0` | 37 | P2 | 7 | none | `e747aaf683f31419ba11a8692d708862c824a8336715236b3151786f2c7c90b2` |
| `air_bias_held_out_0` | 38 | P3 | 7 | none | `df2811da397ac90e89c36f3e349b87ab3f010b3d2d9d51081fb2972bb015601f` |
| `air_bias_held_out_0` | 39 | P4 | 7 | none | `4bec9ea8a62dffc52b583d13dd8634e4a7f7f746cb05a5d85d530efcc54b45dc` |
| `air_bias_held_out_0` | 40 | P0 | 8 | none | `181f740ced51e6d5b8406b00afc74c41c73064b33889570425f60cd15dedc830` |
| `air_bias_held_out_0` | 41 | P1 | 8 | none | `c984a4da2cfcaa028810f3281b7d5e1fb874ba1b7038211e1949336d992c373b` |
| `air_bias_held_out_0` | 42 | P2 | 8 | none | `ec74dea7d4d8539de28d9cf9a600c13586a25832516cc1ce88be32167c5eaa23` |
| `air_bias_held_out_0` | 43 | P3 | 8 | none | `1aa500f463f2f2a47fbd73b8e29cf6b06ef56a8f49cc009baecb4c725d52d190` |
| `air_bias_held_out_0` | 44 | P4 | 8 | none | `639bc1d0509eaadba8161ccd15912789cc1c73800df743ae21eed37269255f80` |
| `air_bias_held_out_0` | 45 | P0 | 9 | none | `a8c50bb0bf8d88e7ff17e87e4c2b2125daf1489b4401e6ab797ffdd7fb6fc4a7` |
| `air_bias_held_out_0` | 46 | P1 | 9 | none | `9c2ed73a837ef15a1d04b036ebd403d4d92089206177e2b5a2bb66705cfae619` |
| `air_bias_held_out_0` | 47 | P2 | 9 | none | `1c333dc94d4da750f88b8e4bdd9e47d5b06d41408f5afb96310fc53c03fae9f0` |
| `air_bias_held_out_0` | 48 | P3 | 9 | none | `b1423a85f62ab862a0a0ce9fb985645fd35f4aaedcb1a8aff4b11f8c8051736a` |
| `air_bias_held_out_0` | 49 | P4 | 9 | none | `97d87b45ad1f57c556a8e71507778eb989543800e7b4bae9eefcf65e92aa9663` |

## Experiments and software

| Experiment | File SHA-256 | Reference | Episodes | Decisions | Their time (s) |
| --- | --- | --- | --- | --- | --- |
| `air_bias_held_out_0` | `3549c0fb3a33b3bf8a4be60a832f1c2b4ce8f9488ed7f3f1ea8b234cd094fd59` | none | 50 | 342720 | 20.33 |

`air_bias_held_out_0` ran with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf; scored with greenhouse-sim 0.9.0, protocol 0.9.0, Python 3.14.4, commit 50ae1bbf.

The runner records no wall time for an experiment: the decisions' time is the policies' own, on the runner's timer.
