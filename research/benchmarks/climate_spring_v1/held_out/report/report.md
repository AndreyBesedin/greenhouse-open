# Benchmark `climate-spring`, version 1: a report

- **Benchmark:** `climate-spring` version 1, SHA-256 `80bf2cab33524d5cf62cb6a37916c8b01052abaf7bdcf5e23e9959d00acbf6c6`.
- **Scored:** each episode on the benchmark itself.
- **Conditions:** 10 of the benchmark's held-out conditions, the same for every experiment: 0, seed 101, its scenario's weather; 1, seed 102, its scenario's weather; 2, seed 103, its scenario's weather; 3, seed 104, its scenario's weather; 4, seed 105, its scenario's weather; 5, seed 106, its scenario's weather; 6, seed 107, its scenario's weather; 7, seed 108, its scenario's weather; 8, seed 109, its scenario's weather; 9, seed 110, its scenario's weather.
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
| controller-loops | privileged | `controller_loops` 1 | `greenhouse_sim.baselines.controller_loops:ControllerLoops` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` | none |
| economic-nmpc | oracle | `economic_nmpc` 1 | `greenhouse_sim.baselines.economic_nmpc:EconomicNmpc` | `19abd5b03ce491726ab25e1bbbd5a7d531f5ccefb5e5260f082194216402befd` | none |

## Measures compared

### `actions-by-status` v1, of `cancelled` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| P1 | 1043 | 1038 | 580 | 1032 | 990 | 853 | 1067 | 1063 | 1153 | 1063 | 988.2 |
| P2 | 4928 | 4265 | 4133 | 5217 | 6117 | 4864 | 5992 | 5036 | 3615 | 4548 | 4872 |
| P3 | 8330 | 7593 | 1.054e+04 | 9043 | 1.042e+04 | 1.078e+04 | 9899 | 8756 | 7065 | 9303 | 9172 |
| P4 | 9886 | 8836 | 1.074e+04 | 1.034e+04 | 1.207e+04 | 1.216e+04 | 1.14e+04 | 1.024e+04 | 7903 | 1.034e+04 | 1.039e+04 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 8745 | 7422 | 6226 | 9434 | 1.051e+04 | 8314 | 1.018e+04 | 8958 | 6685 | 8663 | 8513 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -8330 | -7593 | -1.054e+04 | -9043 | -1.042e+04 | -1.078e+04 | -9899 | -8756 | -7065 | -9303 | -9172 | -9893 to -8406 | 10 |
| P1 | -7287 | -6555 | -9955 | -8011 | -9425 | -9929 | -8832 | -7693 | -5912 | -8240 | -8184 | -8976 to -7360 | 10 |
| P2 | -3402 | -3328 | -6402 | -3826 | -4298 | -5918 | -3907 | -3720 | -3450 | -4755 | -4301 | -4989 to -3715 | 10 |
| P4 | 1556 | 1243 | 203 | 1300 | 1659 | 1379 | 1503 | 1488 | 838 | 1038 | 1221 | 938.9 to 1443 | 10 |

### `actions-by-status` v1, of `failed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| P0 | 1.908e-05 | 2.34e-05 | 2.885e-05 | 2.456e-05 | 1.66e-05 | 1.328e-05 | 9.997e-06 | 1.475e-05 | 9.629e-06 | 1.094e-05 | 1.711e-05 |
| P1 | 0.000159 | 0.0001853 | 0.0001982 | 0.0001191 | 0.0001295 | 0.0001476 | 0.0001589 | 0.0001031 | 0.0001553 | 0.0001103 | 0.0001466 |
| P2 | 0.0002567 | 0.0001833 | 0.0001889 | 0.0002804 | 0.0002212 | 0.0002271 | 0.0001146 | 0.0002253 | 0.0001334 | 0.0001821 | 0.0002013 |
| P3 | 0.003186 | 0.0002873 | 0.0003338 | 0.003238 | 0.0005368 | 0.0002036 | 0.0003164 | 0.0001787 | 0.0001398 | 0.0001255 | 0.0008545 |
| P4 | 0.0002941 | 0.0002915 | 0.0003879 | 0.003344 | 0.0002309 | 0.0002437 | 0.0002081 | 0.0001828 | 0.0001568 | 0.0006082 | 0.0005948 |
| controller-loops (privileged) | 3.297e-05 | 2.934e-05 | 3.004e-05 | 2.491e-05 | 2.038e-05 | 2.997e-05 | 2.546e-05 | 2.374e-05 | 2.769e-05 | 2.445e-05 | 2.69e-05 |
| economic-nmpc (oracle) | 3.299 | 3.577 | 6.966 | 4.979 | 2.293 | 3.353 | 3.541 | 1.598 | 1.715 | 1.493 | 3.281 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -0.003166 | -0.0002639 | -0.000305 | -0.003213 | -0.0005202 | -0.0001903 | -0.0003064 | -0.000164 | -0.0001302 | -0.0001146 | -0.0008374 | -0.001704 to -0.0002192 | 10 |
| P1 | -0.003027 | -0.000102 | -0.0001356 | -0.003119 | -0.0004073 | -5.599e-05 | -0.0001574 | -7.565e-05 | 1.555e-05 | -1.53e-05 | -0.0007079 | -0.001581 to -8.536e-05 | 10 |
| P2 | -0.002929 | -0.000104 | -0.0001449 | -0.002957 | -0.0003156 | 2.356e-05 | -0.0002017 | 4.659e-05 | -6.38e-06 | 5.651e-05 | -0.0006532 | -0.0015 to -5.049e-05 | 10 |
| P4 | -0.002891 | 4.191e-06 | 5.403e-05 | 0.0001065 | -0.0003059 | 4.012e-05 | -0.0001083 | 4.118e-06 | 1.701e-05 | 0.0004827 | -0.0002597 | -0.0008963 to 0.0001276 | 10 |

### `decision-time-median` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 7.634e-06 | 6.984e-06 | 7.87e-06 | 7.152e-06 | 6.565e-06 | 4.686e-06 | 3.973e-06 | 6.855e-06 | 3.633e-06 | 4.443e-06 | 5.979e-06 |
| P1 | 2.655e-05 | 3.346e-05 | 1.589e-05 | 4.531e-05 | 2.533e-05 | 1.649e-05 | 4.523e-05 | 2.858e-05 | 4.686e-05 | 2.916e-05 | 3.129e-05 |
| P2 | 4.116e-05 | 4.173e-05 | 3.991e-05 | 4.047e-05 | 3.863e-05 | 4.064e-05 | 3.04e-05 | 4.023e-05 | 3.865e-05 | 3.874e-05 | 3.906e-05 |
| P3 | 9.214e-05 | 6.724e-05 | 9.32e-05 | 9.424e-05 | 7.918e-05 | 8.938e-05 | 7.423e-05 | 6.326e-05 | 8.252e-05 | 6.093e-05 | 7.963e-05 |
| P4 | 0.0001214 | 9.303e-05 | 0.0001062 | 0.0001227 | 0.0001146 | 9.032e-05 | 9.575e-05 | 8.523e-05 | 8.524e-05 | 8.043e-05 | 9.949e-05 |
| controller-loops (privileged) | 1.577e-05 | 1.478e-05 | 1.581e-05 | 8.917e-06 | 8.296e-06 | 1.373e-05 | 1.337e-05 | 1.382e-05 | 8.022e-06 | 1.234e-05 | 1.248e-05 |
| economic-nmpc (oracle) | 8.439e-05 | 7.631e-05 | 6.799e-05 | 8.517e-05 | 7.412e-05 | 6.955e-05 | 6.518e-05 | 6.297e-05 | 5.683e-05 | 5.574e-05 | 6.983e-05 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -8.451e-05 | -6.026e-05 | -8.533e-05 | -8.708e-05 | -7.261e-05 | -8.47e-05 | -7.025e-05 | -5.64e-05 | -7.889e-05 | -5.648e-05 | -7.365e-05 | -8.062e-05 to -6.624e-05 | 10 |
| P1 | -6.559e-05 | -3.378e-05 | -7.731e-05 | -4.893e-05 | -5.385e-05 | -7.289e-05 | -2.9e-05 | -3.467e-05 | -3.566e-05 | -3.177e-05 | -4.834e-05 | -5.948e-05 to -3.806e-05 | 10 |
| P2 | -5.098e-05 | -2.551e-05 | -5.329e-05 | -5.377e-05 | -4.055e-05 | -4.874e-05 | -4.383e-05 | -2.302e-05 | -4.387e-05 | -2.218e-05 | -4.057e-05 | -4.749e-05 to -3.294e-05 | 10 |
| P4 | 2.926e-05 | 2.579e-05 | 1.301e-05 | 2.844e-05 | 3.542e-05 | 9.36e-07 | 2.152e-05 | 2.197e-05 | 2.717e-06 | 1.95e-05 | 1.986e-05 | 1.294e-05 to 2.616e-05 | 10 |

### `decisions-skipped` v1 (decisions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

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
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 | 1.674 to 4.135 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `fan_right` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 | 1.674 to 4.135 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-level-hours` v1, of `heater` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 6.444 | 7.917 | 3.708 | 6.167 | 6.014 | 4.972 | 6.361 | 6.861 | 8.25 | 6.5 | 6.319 |
| P2 | 6.506 | 8.8 | 3.164 | 6.058 | 5.736 | 4.356 | 6.306 | 7.425 | 9.464 | 6.614 | 6.443 |
| P3 | 7.755 | 10.17 | 4.156 | 7.269 | 6.964 | 5.484 | 7.526 | 8.698 | 10.8 | 7.815 | 7.664 |
| P4 | 7.066 | 9.544 | 3.604 | 6.616 | 6.306 | 4.877 | 6.892 | 7.985 | 10.45 | 7.266 | 7.061 |
| controller-loops (privileged) | 6.595 | 9.161 | 2.81 | 6.074 | 5.773 | 4.147 | 6.387 | 7.615 | 9.753 | 6.638 | 6.495 |
| economic-nmpc (oracle) | 5.613 | 8.046 | 2.073 | 5.093 | 4.872 | 3.308 | 5.423 | 6.603 | 8.432 | 5.581 | 5.504 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -7.755 | -10.17 | -4.156 | -7.269 | -6.964 | -5.484 | -7.526 | -8.698 | -10.8 | -7.815 | -7.664 | -8.829 to -6.5 | 10 |
| P1 | -1.31 | -2.256 | -0.4479 | -1.102 | -0.9504 | -0.5117 | -1.165 | -1.837 | -2.547 | -1.315 | -1.344 | -1.772 to -0.9583 | 10 |
| P2 | -1.249 | -1.373 | -0.9924 | -1.21 | -1.228 | -1.128 | -1.22 | -1.273 | -1.333 | -1.201 | -1.221 | -1.279 to -1.155 | 10 |
| P4 | -0.6889 | -0.6285 | -0.5524 | -0.6526 | -0.6587 | -0.6069 | -0.6336 | -0.7125 | -0.3449 | -0.5483 | -0.6027 | -0.6559 to -0.5331 | 10 |

### `device-level-hours` v1, of `roof_vent_1` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 |
| P3 | 0.9364 | 0.4464 | 4.825 | 1.096 | 1.803 | 2.642 | 1.405 | 1.019 | 0.03222 | 1.391 | 1.559 |
| P4 | 1.511 | 0.7786 | 6.933 | 1.763 | 2.855 | 4.115 | 2.205 | 1.635 | 0.07111 | 2.138 | 2.401 |
| controller-loops (privileged) | 1.442 | 0.8886 | 6.216 | 1.599 | 2.558 | 3.751 | 1.972 | 1.528 | 0.1043 | 1.915 | 2.197 |
| economic-nmpc (oracle) | 1.465 | 0.6193 | 8.652 | 2.287 | 3.867 | 6.422 | 2.351 | 1.526 | 0.06389 | 2.832 | 3.009 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 0.8608 | 0.5675 | 2.736 | 1.038 | 1.592 | 2.164 | 1.209 | 0.9175 | 0.09278 | 1.115 | 1.229 | 0.798 to 1.699 | 10 |
| P4 | 0.5746 | 0.3322 | 2.108 | 0.6676 | 1.052 | 1.473 | 0.8003 | 0.6167 | 0.03889 | 0.7476 | 0.8411 | 0.5202 to 1.213 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

### `device-level-hours` v1, of `roof_vent_2` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 |
| P3 | 0.9364 | 0.4464 | 4.825 | 1.096 | 1.803 | 2.642 | 1.405 | 1.019 | 0.03222 | 1.391 | 1.559 |
| P4 | 1.511 | 0.7786 | 6.933 | 1.763 | 2.855 | 4.115 | 2.205 | 1.635 | 0.07111 | 2.138 | 2.401 |
| controller-loops (privileged) | 1.442 | 0.8886 | 6.216 | 1.599 | 2.558 | 3.751 | 1.972 | 1.528 | 0.1043 | 1.915 | 2.197 |
| economic-nmpc (oracle) | 1.465 | 0.6193 | 8.652 | 2.287 | 3.867 | 6.422 | 2.351 | 1.526 | 0.06389 | 2.832 | 3.009 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 0.8608 | 0.5675 | 2.736 | 1.038 | 1.592 | 2.164 | 1.209 | 0.9175 | 0.09278 | 1.115 | 1.229 | 0.798 to 1.699 | 10 |
| P4 | 0.5746 | 0.3322 | 2.108 | 0.6676 | 1.052 | 1.473 | 0.8003 | 0.6167 | 0.03889 | 0.7476 | 0.8411 | 0.5202 to 1.213 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

### `device-level-hours` v1, of `roof_vent_3` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 1.797 | 1.014 | 7.561 | 2.133 | 3.394 | 4.806 | 2.614 | 1.936 | 0.125 | 2.506 | 2.789 |
| P3 | 0.9364 | 0.4464 | 4.825 | 1.096 | 1.803 | 2.642 | 1.405 | 1.019 | 0.03222 | 1.391 | 1.559 |
| P4 | 1.511 | 0.7786 | 6.933 | 1.763 | 2.855 | 4.115 | 2.205 | 1.635 | 0.07111 | 2.138 | 2.401 |
| controller-loops (privileged) | 1.442 | 0.8886 | 6.216 | 1.599 | 2.558 | 3.751 | 1.972 | 1.528 | 0.1043 | 1.915 | 2.197 |
| economic-nmpc (oracle) | 1.465 | 0.6193 | 8.652 | 2.287 | 3.867 | 6.422 | 2.351 | 1.526 | 0.06389 | 2.832 | 3.009 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | 0.8608 | 0.5675 | 2.736 | 1.038 | 1.592 | 2.164 | 1.209 | 0.9175 | 0.09278 | 1.115 | 1.229 | 0.798 to 1.699 | 10 |
| P4 | 0.5746 | 0.3322 | 2.108 | 0.6676 | 1.052 | 1.473 | 0.8003 | 0.6167 | 0.03889 | 0.7476 | 0.8411 | 0.5202 to 1.213 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 20 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 21 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 25 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 26 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 30 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 31 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 35 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 36 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 40 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 41 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 45 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 46 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

### `device-switches` v1, of `fan_left` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 | 55.07 to 87.93 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-switches` v1, of `fan_right` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 | 55.07 to 87.93 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `device-switches` v1, of `heater` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 151 | 145.2 | 89 | 148.2 | 142.5 | 119.2 | 152.5 | 151.2 | 166.5 | 154.5 | 142 |
| P2 | 333.7 | 347.2 | 205.2 | 328.7 | 306.2 | 264.3 | 335.8 | 331 | 406.2 | 353.7 | 321.2 |
| P3 | 688.3 | 757 | 598.2 | 686.3 | 628.3 | 609.5 | 676.7 | 706 | 888.5 | 721.7 | 696 |
| P4 | 662 | 779.2 | 566.2 | 651.3 | 592.3 | 576.3 | 664.2 | 688.8 | 955.8 | 722.3 | 685.9 |
| controller-loops (privileged) | 1294 | 1337 | 797.8 | 1280 | 1201 | 1043 | 1295 | 1289 | 1566 | 1368 | 1247 |
| economic-nmpc (oracle) | 625.3 | 715.8 | 398.2 | 615.5 | 587.2 | 501.8 | 625.7 | 652.3 | 808.8 | 672.5 | 620.3 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -688.3 | -757 | -598.2 | -686.3 | -628.3 | -609.5 | -676.7 | -706 | -888.5 | -721.7 | -696 | -750.2 to -652 | 10 |
| P1 | -537.3 | -611.8 | -509.2 | -538.2 | -485.8 | -490.3 | -524.2 | -554.8 | -722 | -567.2 | -554.1 | -600 to -519.2 | 10 |
| P2 | -354.7 | -409.8 | -393 | -357.7 | -322.2 | -345.2 | -340.8 | -375 | -482.3 | -368 | -374.9 | -404.6 to -351.8 | 10 |
| P4 | -26.33 | 22.17 | -32 | -35 | -36 | -33.17 | -12.5 | -17.17 | 67.33 | 0.6667 | -10.2 | -26.63 to 11.57 | 10 |

### `device-switches` v1, of `roof_vent_1` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 |
| P3 | 164.8 | 123.5 | 298.3 | 183.3 | 286.8 | 307.7 | 239 | 172.8 | 13.17 | 187.7 | 197.7 |
| P4 | 244.7 | 181.2 | 313.7 | 254.7 | 375.3 | 384 | 317.7 | 248.2 | 27 | 233 | 257.9 |
| controller-loops (privileged) | 63.33 | 31 | 55.33 | 52 | 81.67 | 106.2 | 61 | 73.67 | 13.67 | 76.67 | 61.45 |
| economic-nmpc (oracle) | 214.5 | 133 | 177.2 | 243.7 | 310.5 | 220 | 275 | 204 | 21.67 | 199.7 | 199.9 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -92.83 | -64.83 | -217.7 | -102.7 | -172.5 | -225 | -137.3 | -100.5 | -3.833 | -131 | -124.8 | -164.7 to -84.08 | 10 |
| P4 | 79.83 | 57.67 | 15.33 | 71.33 | 88.5 | 76.33 | 78.67 | 75.33 | 13.83 | 45.33 | 60.22 | 43.35 to 74.62 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 20 gives no value of 'device-switches' for 'roof_vent_1'; episode 21 gives no value of 'device-switches' for 'roof_vent_1'; episode 25 gives no value of 'device-switches' for 'roof_vent_1'; episode 26 gives no value of 'device-switches' for 'roof_vent_1'; episode 30 gives no value of 'device-switches' for 'roof_vent_1'; episode 31 gives no value of 'device-switches' for 'roof_vent_1'; episode 35 gives no value of 'device-switches' for 'roof_vent_1'; episode 36 gives no value of 'device-switches' for 'roof_vent_1'; episode 40 gives no value of 'device-switches' for 'roof_vent_1'; episode 41 gives no value of 'device-switches' for 'roof_vent_1'; episode 45 gives no value of 'device-switches' for 'roof_vent_1'; episode 46 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

### `device-switches` v1, of `roof_vent_2` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 |
| P3 | 164.8 | 123.5 | 298.3 | 183.3 | 286.8 | 307.7 | 239 | 172.8 | 13.17 | 187.7 | 197.7 |
| P4 | 244.7 | 181.2 | 313.7 | 254.7 | 375.3 | 384 | 317.7 | 248.2 | 27 | 233 | 257.9 |
| controller-loops (privileged) | 63.33 | 31 | 55.33 | 52 | 81.67 | 106.2 | 61 | 73.67 | 13.67 | 76.67 | 61.45 |
| economic-nmpc (oracle) | 214.5 | 133 | 177.2 | 243.7 | 310.5 | 220 | 275 | 204 | 21.67 | 199.7 | 199.9 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -92.83 | -64.83 | -217.7 | -102.7 | -172.5 | -225 | -137.3 | -100.5 | -3.833 | -131 | -124.8 | -164.7 to -84.08 | 10 |
| P4 | 79.83 | 57.67 | 15.33 | 71.33 | 88.5 | 76.33 | 78.67 | 75.33 | 13.83 | 45.33 | 60.22 | 43.35 to 74.62 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 20 gives no value of 'device-switches' for 'roof_vent_2'; episode 21 gives no value of 'device-switches' for 'roof_vent_2'; episode 25 gives no value of 'device-switches' for 'roof_vent_2'; episode 26 gives no value of 'device-switches' for 'roof_vent_2'; episode 30 gives no value of 'device-switches' for 'roof_vent_2'; episode 31 gives no value of 'device-switches' for 'roof_vent_2'; episode 35 gives no value of 'device-switches' for 'roof_vent_2'; episode 36 gives no value of 'device-switches' for 'roof_vent_2'; episode 40 gives no value of 'device-switches' for 'roof_vent_2'; episode 41 gives no value of 'device-switches' for 'roof_vent_2'; episode 45 gives no value of 'device-switches' for 'roof_vent_2'; episode 46 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

### `device-switches` v1, of `roof_vent_3` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c |
| P2 | 72 | 58.67 | 80.67 | 80.67 | 114.3 | 82.67 | 101.7 | 72.33 | 9.333 | 56.67 | 72.9 |
| P3 | 164.8 | 123.5 | 298.3 | 183.3 | 286.8 | 307.7 | 239 | 172.8 | 13.17 | 187.7 | 197.7 |
| P4 | 244.7 | 181.2 | 313.7 | 254.7 | 375.3 | 384 | 317.7 | 248.2 | 27 | 233 | 257.9 |
| controller-loops (privileged) | 63.33 | 31 | 55.33 | 52 | 81.67 | 106.2 | 61 | 73.67 | 13.67 | 76.67 | 61.45 |
| economic-nmpc (oracle) | 214.5 | 133 | 177.2 | 243.7 | 310.5 | 220 | 275 | 204 | 21.67 | 199.7 | 199.9 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P1 | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | n/c | none | 10 |
| P2 | -92.83 | -64.83 | -217.7 | -102.7 | -172.5 | -225 | -137.3 | -100.5 | -3.833 | -131 | -124.8 | -164.7 to -84.08 | 10 |
| P4 | 79.83 | 57.67 | 15.33 | 71.33 | 88.5 | 76.33 | 78.67 | 75.33 | 13.83 | 45.33 | 60.22 | 43.35 to 74.62 | 10 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 20 gives no value of 'device-switches' for 'roof_vent_3'; episode 21 gives no value of 'device-switches' for 'roof_vent_3'; episode 25 gives no value of 'device-switches' for 'roof_vent_3'; episode 26 gives no value of 'device-switches' for 'roof_vent_3'; episode 30 gives no value of 'device-switches' for 'roof_vent_3'; episode 31 gives no value of 'device-switches' for 'roof_vent_3'; episode 35 gives no value of 'device-switches' for 'roof_vent_3'; episode 36 gives no value of 'device-switches' for 'roof_vent_3'; episode 40 gives no value of 'device-switches' for 'roof_vent_3'; episode 41 gives no value of 'device-switches' for 'roof_vent_3'; episode 45 gives no value of 'device-switches' for 'roof_vent_3'; episode 46 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

### `heat-given` v1 (MJ m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 36.25 | 44.53 | 20.86 | 34.69 | 33.83 | 27.97 | 35.78 | 38.59 | 46.41 | 36.56 | 35.55 |
| P2 | 36.59 | 49.5 | 17.8 | 34.08 | 32.27 | 24.5 | 35.47 | 41.77 | 53.23 | 37.2 | 36.24 |
| P3 | 43.62 | 57.22 | 23.38 | 40.89 | 39.17 | 30.85 | 42.33 | 48.93 | 60.73 | 43.96 | 43.11 |
| P4 | 39.75 | 53.69 | 20.27 | 37.22 | 35.47 | 27.43 | 38.77 | 44.92 | 58.79 | 40.87 | 39.72 |
| controller-loops (privileged) | 37.1 | 51.53 | 15.81 | 34.17 | 32.47 | 23.33 | 35.93 | 42.83 | 54.86 | 37.34 | 36.54 |
| economic-nmpc (oracle) | 31.58 | 45.26 | 11.66 | 28.65 | 27.4 | 18.61 | 30.5 | 37.14 | 47.43 | 31.4 | 30.96 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -43.62 | -57.22 | -23.38 | -40.89 | -39.17 | -30.85 | -42.33 | -48.93 | -60.73 | -43.96 | -43.11 | -49.66 to -36.56 | 10 |
| P1 | -7.37 | -12.69 | -2.52 | -6.199 | -5.346 | -2.878 | -6.552 | -10.33 | -14.33 | -7.395 | -7.561 | -9.966 to -5.391 | 10 |
| P2 | -7.027 | -7.722 | -5.582 | -6.809 | -6.909 | -6.347 | -6.865 | -7.16 | -7.498 | -6.755 | -6.867 | -7.196 to -6.497 | 10 |
| P4 | -3.875 | -3.535 | -3.107 | -3.671 | -3.705 | -3.414 | -3.564 | -4.008 | -1.94 | -3.084 | -3.39 | -3.69 to -2.999 | 10 |

### `hours-humidity-above-limit` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 17.63 | 17.52 | 17.92 | 16.62 | 18.7 | 16.92 | 16.97 | 15.98 | 17.17 | 17.73 | 17.32 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 17.63 | 17.52 | 17.92 | 16.62 | 18.7 | 16.92 | 16.97 | 15.98 | 17.17 | 17.73 | 17.32 | 16.88 to 17.76 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `hours-temperature-outside-band-by-day` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 38 | 41.73 | 52.88 | 40.98 | 47.78 | 46.28 | 45.9 | 38.2 | 43.35 | 46.87 | 44.2 |
| P1 | 33.2 | 35.85 | 50.52 | 35.85 | 43.75 | 42.2 | 40.97 | 33.35 | 34.02 | 40.93 | 39.06 |
| P2 | 4.467 | 6.717 | 19.48 | 4.35 | 3.717 | 3.233 | 4.5 | 5.283 | 10.1 | 6.383 | 6.823 |
| P3 | 7.983 | 5.033 | 33.48 | 8.483 | 12.6 | 21.28 | 9.65 | 8.867 | 6.283 | 13.52 | 12.72 |
| P4 | 10.32 | 12.45 | 26.33 | 10.67 | 9.65 | 11.83 | 9.867 | 11.43 | 14.72 | 11.58 | 12.88 |
| controller-loops (privileged) | 0.2 | 0.3167 | 18.57 | 0.2167 | 0.2 | 1 | 0.2167 | 0.2833 | 0.2667 | 0.2833 | 2.155 |
| economic-nmpc (oracle) | 14.22 | 20.73 | 25.08 | 14.98 | 10.48 | 9.433 | 13.5 | 15.72 | 32.53 | 19.03 | 17.57 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 30.02 | 36.7 | 19.4 | 32.5 | 35.18 | 25 | 36.25 | 29.33 | 37.07 | 33.35 | 31.48 | 27.91 to 34.57 | 10 |
| P1 | 25.22 | 30.82 | 17.03 | 27.37 | 31.15 | 20.92 | 31.32 | 24.48 | 27.73 | 27.42 | 26.34 | 23.49 to 28.85 | 10 |
| P2 | -3.517 | 1.683 | -14 | -4.133 | -8.883 | -18.05 | -5.15 | -3.583 | 3.817 | -7.133 | -5.895 | -9.898 to -2.11 | 10 |
| P4 | 2.333 | 7.417 | -7.15 | 2.183 | -2.95 | -9.45 | 0.2167 | 2.567 | 8.433 | -1.933 | 0.1667 | -3.283 to 3.5 | 10 |

### `hours-temperature-outside-band-by-night` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 69.75 | 71.58 | 64.28 | 69.03 | 68.17 | 66.25 | 69.22 | 70.3 | 72 | 69.43 | 69 |
| P1 | 31.3 | 37.18 | 32.33 | 28.98 | 28.63 | 30.18 | 28.82 | 35.25 | 36.8 | 29.25 | 31.87 |
| P2 | 21.3 | 27.98 | 11.58 | 19.65 | 19.75 | 15.28 | 19.92 | 22.42 | 26.08 | 19.82 | 20.38 |
| P3 | 1.533 | 0.8833 | 4.317 | 1.817 | 1.633 | 2.667 | 1.65 | 1.283 | 1.033 | 1.55 | 1.837 |
| P4 | 1.25 | 1.7 | 1.783 | 0.7167 | 0.6667 | 0.3167 | 1.133 | 1.717 | 2.1 | 1 | 1.238 |
| controller-loops (privileged) | 0 | 0 | 1.633 | 0 | 0 | 0.2 | 0 | 0 | 0 | 0.03333 | 0.1867 |
| economic-nmpc (oracle) | 64.13 | 65.43 | 58.9 | 63.68 | 63.27 | 62.13 | 63.37 | 64.62 | 65.93 | 63.97 | 63.54 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 68.22 | 70.7 | 59.97 | 67.22 | 66.53 | 63.58 | 67.57 | 69.02 | 70.97 | 67.88 | 67.16 | 65.09 to 68.94 | 10 |
| P1 | 29.77 | 36.3 | 28.02 | 27.17 | 27 | 27.52 | 27.17 | 33.97 | 35.77 | 27.7 | 30.04 | 28 to 32.45 | 10 |
| P2 | 19.77 | 27.1 | 7.267 | 17.83 | 18.12 | 12.62 | 18.27 | 21.13 | 25.05 | 18.27 | 18.54 | 15.12 to 21.77 | 10 |
| P4 | -0.2833 | 0.8167 | -2.533 | -1.1 | -0.9667 | -2.35 | -0.5167 | 0.4333 | 1.067 | -0.55 | -0.5983 | -1.32 to 0.1083 | 10 |

### `humidity-above-limit` v1 (%·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 37.49 | 35.27 | 33.77 | 28.54 | 37.57 | 26.11 | 24.74 | 33.73 | 38.73 | 35.01 | 33.09 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 37.49 | 35.27 | 33.77 | 28.54 | 37.57 | 26.11 | 24.74 | 33.73 | 38.73 | 35.01 | 33.09 | 30.12 to 35.83 | 10 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 10 |

### `priced-score` v1 (currency m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 21.2 | 28.19 | 15.66 | 19.64 | 20.07 | 16.14 | 21.31 | 24.55 | 28.65 | 21.72 | 21.71 |
| P1 | 4.976 | 5.934 | 10.17 | 4.758 | 5.702 | 6.516 | 5.394 | 5.984 | 5.868 | 5.852 | 6.115 |
| P2 | 1.562 | 2.273 | 1.395 | 1.417 | 1.363 | 0.9432 | 1.494 | 1.839 | 2.375 | 1.568 | 1.623 |
| P3 | 1.2 | 1.517 | 1.851 | 1.129 | 1.119 | 1.074 | 1.18 | 1.335 | 1.637 | 1.276 | 1.332 |
| P4 | 1.274 | 1.744 | 1.46 | 1.196 | 1.115 | 0.8916 | 1.239 | 1.436 | 1.949 | 1.317 | 1.362 |
| controller-loops (privileged) | 0.938 | 1.304 | 1.209 | 0.8646 | 0.8209 | 0.5994 | 0.9069 | 1.083 | 1.385 | 0.9444 | 1.006 |
| economic-nmpc (oracle) | 1.435 | 1.874 | 1.521 | 1.359 | 1.292 | 1.023 | 1.39 | 1.606 | 1.998 | 1.452 | 1.495 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 20 | 26.68 | 13.81 | 18.51 | 18.95 | 15.06 | 20.13 | 23.22 | 27.02 | 20.45 | 20.38 | 17.9 to 23.01 | 10 |
| P1 | 3.776 | 4.417 | 8.32 | 3.629 | 4.583 | 5.442 | 4.213 | 4.649 | 4.231 | 4.576 | 4.784 | 4.166 to 5.678 | 10 |
| P2 | 0.3629 | 0.7562 | -0.4564 | 0.2873 | 0.2444 | -0.1305 | 0.3135 | 0.5042 | 0.7378 | 0.2918 | 0.2911 | 0.06512 to 0.4959 | 10 |
| P4 | 0.07487 | 0.2274 | -0.3909 | 0.0667 | -0.004098 | -0.1822 | 0.0589 | 0.1013 | 0.3119 | 0.04131 | 0.03053 | -0.09286 to 0.1386 | 10 |

### `temperature-outside-band-by-day` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 163.6 | 189.4 | 300.5 | 165.6 | 180.9 | 204 | 183.8 | 182.6 | 235.1 | 213.6 | 201.9 |
| P1 | 84.18 | 69.56 | 275 | 88.36 | 119.7 | 158 | 106.7 | 91.42 | 70.27 | 119.4 | 118.2 |
| P2 | 3.166 | 5.842 | 26.43 | 3.068 | 2.519 | 1.732 | 3.023 | 4.104 | 7.929 | 4.374 | 6.219 |
| P3 | 2.912 | 2.432 | 37.41 | 2.838 | 3.978 | 8.989 | 3.26 | 3.128 | 3.429 | 5.228 | 7.36 |
| P4 | 9.02 | 12.63 | 30.69 | 8.631 | 7.368 | 6.704 | 8.76 | 9.88 | 15.19 | 9.575 | 11.85 |
| controller-loops (privileged) | 0.2515 | 0.3748 | 25.96 | 0.2557 | 0.2141 | 0.3918 | 0.1945 | 0.3039 | 0.3092 | 0.2621 | 2.852 |
| economic-nmpc (oracle) | 3.163 | 5.04 | 27.08 | 3.328 | 2.352 | 2.231 | 2.948 | 3.32 | 7.389 | 4.025 | 6.088 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 160.7 | 186.9 | 263.1 | 162.7 | 176.9 | 195.1 | 180.5 | 179.5 | 231.7 | 208.4 | 194.5 | 177.5 to 214.9 | 10 |
| P1 | 81.26 | 67.13 | 237.6 | 85.52 | 115.7 | 149 | 103.4 | 88.29 | 66.84 | 114.1 | 110.9 | 85.26 to 144.4 | 10 |
| P2 | 0.2546 | 3.41 | -10.98 | 0.2302 | -1.459 | -7.257 | -0.2367 | 0.9766 | 4.5 | -0.8548 | -1.141 | -4.108 to 1.361 | 10 |
| P4 | 6.108 | 10.2 | -6.717 | 5.793 | 3.39 | -2.285 | 5.501 | 6.752 | 11.77 | 4.346 | 4.485 | 1.079 to 7.476 | 10 |

### `temperature-outside-band-by-night` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 536.8 | 744.5 | 215.9 | 484.4 | 481.9 | 329.6 | 522.3 | 630.1 | 713.6 | 504.6 | 516.4 |
| P1 | 51.38 | 91.01 | 46.61 | 41.24 | 42.09 | 35.79 | 43.21 | 75.8 | 86.53 | 45.12 | 55.88 |
| P2 | 18.32 | 28.54 | 5.179 | 15.66 | 15.95 | 9.227 | 17.12 | 22.29 | 26.73 | 16.78 | 17.58 |
| P3 | 0.607 | 0.2871 | 4.747 | 0.6222 | 0.5734 | 1.015 | 0.6985 | 0.4731 | 0.3628 | 0.5546 | 0.994 |
| P4 | 0.2343 | 0.6262 | 1.033 | 0.1218 | 0.1442 | 0.08137 | 0.1406 | 0.4497 | 0.6162 | 0.1638 | 0.3611 |
| controller-loops (privileged) | 0 | 0 | 1.125 | 0 | 0 | 0.08823 | 0 | 0 | 0 | 0.001179 | 0.1214 |
| economic-nmpc (oracle) | 18.27 | 19.58 | 13.88 | 18.02 | 17.79 | 16.32 | 17.9 | 19.15 | 19.56 | 18.11 | 17.86 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Condition 4 | Condition 5 | Condition 6 | Condition 7 | Condition 8 | Condition 9 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 536.2 | 744.2 | 211.1 | 483.8 | 481.3 | 328.5 | 521.6 | 629.6 | 713.2 | 504.1 | 515.4 | 417.9 to 608.1 | 10 |
| P1 | 50.77 | 90.73 | 41.87 | 40.62 | 41.52 | 34.77 | 42.52 | 75.32 | 86.17 | 44.57 | 54.89 | 43.51 to 68.23 | 10 |
| P2 | 17.72 | 28.25 | 0.4324 | 15.04 | 15.38 | 8.213 | 16.43 | 21.82 | 26.36 | 16.23 | 16.59 | 11.65 to 21.22 | 10 |
| P4 | -0.3727 | 0.339 | -3.714 | -0.5004 | -0.4292 | -0.9331 | -0.5579 | -0.02337 | 0.2534 | -0.3908 | -0.6329 | -1.399 to -0.1074 | 10 |

## Feasibility

An episode meets a constraint when how far outside its bounds it went, integrated, is within the benchmark's tolerance. Each episode that does not is named here, and kept in every other table.

### `air-temperature-by-day`: `temperature-outside-band-by-day` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 8 | 2 | 0 |
| P3 | 8 | 2 | 0 |
| P4 | 0 | 10 | 0 |
| controller-loops (privileged) | 9 | 1 | 0 |
| economic-nmpc (oracle) | 8 | 2 | 0 |

Not met:

- P0: episode 0 of `climate_spring_held_out` (condition 0, seed none), 163.6 K·h
- P0: episode 5 of `climate_spring_held_out` (condition 1, seed none), 189.4 K·h
- P0: episode 10 of `climate_spring_held_out` (condition 2, seed none), 300.5 K·h
- P0: episode 15 of `climate_spring_held_out` (condition 3, seed none), 165.6 K·h
- P0: episode 20 of `climate_spring_held_out` (condition 4, seed none), 180.9 K·h
- P0: episode 25 of `climate_spring_held_out` (condition 5, seed none), 204 K·h
- P0: episode 30 of `climate_spring_held_out` (condition 6, seed none), 183.8 K·h
- P0: episode 35 of `climate_spring_held_out` (condition 7, seed none), 182.6 K·h
- P0: episode 40 of `climate_spring_held_out` (condition 8, seed none), 235.1 K·h
- P0: episode 45 of `climate_spring_held_out` (condition 9, seed none), 213.6 K·h
- P1: episode 1 of `climate_spring_held_out` (condition 0, seed none), 84.18 K·h
- P1: episode 6 of `climate_spring_held_out` (condition 1, seed none), 69.56 K·h
- P1: episode 11 of `climate_spring_held_out` (condition 2, seed none), 275 K·h
- P1: episode 16 of `climate_spring_held_out` (condition 3, seed none), 88.36 K·h
- P1: episode 21 of `climate_spring_held_out` (condition 4, seed none), 119.7 K·h
- P1: episode 26 of `climate_spring_held_out` (condition 5, seed none), 158 K·h
- P1: episode 31 of `climate_spring_held_out` (condition 6, seed none), 106.7 K·h
- P1: episode 36 of `climate_spring_held_out` (condition 7, seed none), 91.42 K·h
- P1: episode 41 of `climate_spring_held_out` (condition 8, seed none), 70.27 K·h
- P1: episode 46 of `climate_spring_held_out` (condition 9, seed none), 119.4 K·h
- P2: episode 12 of `climate_spring_held_out` (condition 2, seed none), 26.43 K·h
- P2: episode 42 of `climate_spring_held_out` (condition 8, seed none), 7.929 K·h
- P3: episode 13 of `climate_spring_held_out` (condition 2, seed none), 37.41 K·h
- P3: episode 28 of `climate_spring_held_out` (condition 5, seed none), 8.989 K·h
- P4: episode 4 of `climate_spring_held_out` (condition 0, seed none), 9.02 K·h
- P4: episode 9 of `climate_spring_held_out` (condition 1, seed none), 12.63 K·h
- P4: episode 14 of `climate_spring_held_out` (condition 2, seed none), 30.69 K·h
- P4: episode 19 of `climate_spring_held_out` (condition 3, seed none), 8.631 K·h
- P4: episode 24 of `climate_spring_held_out` (condition 4, seed none), 7.368 K·h
- P4: episode 29 of `climate_spring_held_out` (condition 5, seed none), 6.704 K·h
- P4: episode 34 of `climate_spring_held_out` (condition 6, seed none), 8.76 K·h
- P4: episode 39 of `climate_spring_held_out` (condition 7, seed none), 9.88 K·h
- P4: episode 44 of `climate_spring_held_out` (condition 8, seed none), 15.19 K·h
- P4: episode 49 of `climate_spring_held_out` (condition 9, seed none), 9.575 K·h
- controller-loops: episode 2 of `climate_spring_held_out_loops` (condition 2, seed none), 25.96 K·h
- economic-nmpc: episode 2 of `climate_spring_held_out_nmpc` (condition 2, seed none), 27.08 K·h
- economic-nmpc: episode 8 of `climate_spring_held_out_nmpc` (condition 8, seed none), 7.389 K·h

### `air-temperature-by-night`: `temperature-outside-band-by-night` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 10 | 0 |
| P1 | 0 | 10 | 0 |
| P2 | 1 | 9 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |
| controller-loops (privileged) | 10 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 10 | 0 |

Not met:

- P0: episode 0 of `climate_spring_held_out` (condition 0, seed none), 536.8 K·h
- P0: episode 5 of `climate_spring_held_out` (condition 1, seed none), 744.5 K·h
- P0: episode 10 of `climate_spring_held_out` (condition 2, seed none), 215.9 K·h
- P0: episode 15 of `climate_spring_held_out` (condition 3, seed none), 484.4 K·h
- P0: episode 20 of `climate_spring_held_out` (condition 4, seed none), 481.9 K·h
- P0: episode 25 of `climate_spring_held_out` (condition 5, seed none), 329.6 K·h
- P0: episode 30 of `climate_spring_held_out` (condition 6, seed none), 522.3 K·h
- P0: episode 35 of `climate_spring_held_out` (condition 7, seed none), 630.1 K·h
- P0: episode 40 of `climate_spring_held_out` (condition 8, seed none), 713.6 K·h
- P0: episode 45 of `climate_spring_held_out` (condition 9, seed none), 504.6 K·h
- P1: episode 1 of `climate_spring_held_out` (condition 0, seed none), 51.38 K·h
- P1: episode 6 of `climate_spring_held_out` (condition 1, seed none), 91.01 K·h
- P1: episode 11 of `climate_spring_held_out` (condition 2, seed none), 46.61 K·h
- P1: episode 16 of `climate_spring_held_out` (condition 3, seed none), 41.24 K·h
- P1: episode 21 of `climate_spring_held_out` (condition 4, seed none), 42.09 K·h
- P1: episode 26 of `climate_spring_held_out` (condition 5, seed none), 35.79 K·h
- P1: episode 31 of `climate_spring_held_out` (condition 6, seed none), 43.21 K·h
- P1: episode 36 of `climate_spring_held_out` (condition 7, seed none), 75.8 K·h
- P1: episode 41 of `climate_spring_held_out` (condition 8, seed none), 86.53 K·h
- P1: episode 46 of `climate_spring_held_out` (condition 9, seed none), 45.12 K·h
- P2: episode 2 of `climate_spring_held_out` (condition 0, seed none), 18.32 K·h
- P2: episode 7 of `climate_spring_held_out` (condition 1, seed none), 28.54 K·h
- P2: episode 17 of `climate_spring_held_out` (condition 3, seed none), 15.66 K·h
- P2: episode 22 of `climate_spring_held_out` (condition 4, seed none), 15.95 K·h
- P2: episode 27 of `climate_spring_held_out` (condition 5, seed none), 9.227 K·h
- P2: episode 32 of `climate_spring_held_out` (condition 6, seed none), 17.12 K·h
- P2: episode 37 of `climate_spring_held_out` (condition 7, seed none), 22.29 K·h
- P2: episode 42 of `climate_spring_held_out` (condition 8, seed none), 26.73 K·h
- P2: episode 47 of `climate_spring_held_out` (condition 9, seed none), 16.78 K·h
- economic-nmpc: episode 0 of `climate_spring_held_out_nmpc` (condition 0, seed none), 18.27 K·h
- economic-nmpc: episode 1 of `climate_spring_held_out_nmpc` (condition 1, seed none), 19.58 K·h
- economic-nmpc: episode 2 of `climate_spring_held_out_nmpc` (condition 2, seed none), 13.88 K·h
- economic-nmpc: episode 3 of `climate_spring_held_out_nmpc` (condition 3, seed none), 18.02 K·h
- economic-nmpc: episode 4 of `climate_spring_held_out_nmpc` (condition 4, seed none), 17.79 K·h
- economic-nmpc: episode 5 of `climate_spring_held_out_nmpc` (condition 5, seed none), 16.32 K·h
- economic-nmpc: episode 6 of `climate_spring_held_out_nmpc` (condition 6, seed none), 17.9 K·h
- economic-nmpc: episode 7 of `climate_spring_held_out_nmpc` (condition 7, seed none), 19.15 K·h
- economic-nmpc: episode 8 of `climate_spring_held_out_nmpc` (condition 8, seed none), 19.56 K·h
- economic-nmpc: episode 9 of `climate_spring_held_out_nmpc` (condition 9, seed none), 18.11 K·h

### `air-humidity`: `humidity-above-limit` v1 within 36 %·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 7 | 3 | 0 |
| P1 | 10 | 0 | 0 |
| P2 | 10 | 0 | 0 |
| P3 | 10 | 0 | 0 |
| P4 | 10 | 0 | 0 |
| controller-loops (privileged) | 10 | 0 | 0 |
| economic-nmpc (oracle) | 10 | 0 | 0 |

Not met:

- P0: episode 0 of `climate_spring_held_out` (condition 0, seed none), 37.49 %·h
- P0: episode 20 of `climate_spring_held_out` (condition 4, seed none), 37.57 %·h
- P0: episode 40 of `climate_spring_held_out` (condition 8, seed none), 38.73 %·h

## Trade-off: heat given against hours outside the band

Each policy's `heat-given` v1 against its hours outside the band, `hours-temperature-outside-band-by-day` v1 and `hours-temperature-outside-band-by-night` v1 summed, each a mean over the conditions. On the front: no other matched policy has as little of both and less of one.

| Policy | Heat given | Hours outside | On the front |
| --- | --- | --- | --- |
| P0 | 0 | 113.2 | yes |
| P1 | 35.55 | 70.94 | yes |
| P2 | 36.24 | 27.2 | yes |
| P3 | 43.11 | 14.55 | no |
| P4 | 39.72 | 14.12 | yes |
| controller-loops (privileged) | 36.54 | 2.342 | not compared |
| economic-nmpc (oracle) | 30.96 | 81.12 | not compared |

## Priced ranking

### `priced-score` v1 (currency m⁻²)

Worked out again from the measures it weighs, at the benchmark's prices, its penalty prices (`temperature-by-day-penalty`, `temperature-by-night-penalty`, `humidity-penalty`) at half, as stated and double, and its other prices as stated; each a mean over the conditions, ranked the least first. Its penalties are a convention the benchmark states, not a loss a greenhouse measured; it is shown beside the measures it weighs, never in their place.

| Policy | ×0.5 | ×0.5 rank | ×1 | ×1 rank | ×2 | ×2 rank |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | 10.86 | 5 | 21.71 | 5 | 43.43 | 5 |
| P1 | 3.503 | 4 | 6.115 | 4 | 11.34 | 4 |
| P2 | 1.266 | 3 | 1.623 | 3 | 2.337 | 3 |
| P3 | 1.206 | 2 | 1.332 | 1 | 1.582 | 1 |
| P4 | 1.179 | 1 | 1.362 | 2 | 1.728 | 2 |
| controller-loops (privileged) | 0.9609 | — | 1.006 | — | 1.095 | — |
| economic-nmpc (oracle) | 1.136 | — | 1.495 | — | 2.213 | — |

The ranking turns on the penalty prices:

- ×0.5: P3 ranks 2, 1 at the stated prices
- ×0.5: P4 ranks 1, 2 at the stated prices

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
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## References

Each run as an experiment of its own, on the same conditions, as it departs from the benchmark in its scenario or its budget.

| Reference | Information | Description | Experiment |
| --- | --- | --- | --- |
| controller-loops | privileged | The house's own climate controller: its heating and venting loops, reading the house's true air rather than its sensors, set to hold the benchmark's bands. Run as the benchmark greenhouse with its loops, by a policy that keeps everything. | `climate_spring_held_out_loops` |
| economic-nmpc | oracle | A published economic controller, Panagopoulos et al. (2025), given the weather to come as it will be: every 15 minutes, its next 6 hours. | `climate_spring_held_out_nmpc` |

## Records

| Experiment | Episode | Policy | Condition | Seed | Record SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `climate_spring_held_out` | 0 | P0 | 0 | none | `f57b6ad1aa51800be621daba98e5d07da6bb3f2211f3b011c12f07f90da52076` |
| `climate_spring_held_out` | 1 | P1 | 0 | none | `12ca7b9b8fc7c12a3c5646359013de189b0198343228e55a468cc779446f388f` |
| `climate_spring_held_out` | 2 | P2 | 0 | none | `4ac03d5816e21aa7cd2cd8c28bfa45c82d0652df10527805aa1ff980c8772715` |
| `climate_spring_held_out` | 3 | P3 | 0 | none | `128c0bc2d0e328d6ad8e47ef5f37cf99d9a548eddccf327eb0a5fef1ef0a789c` |
| `climate_spring_held_out` | 4 | P4 | 0 | none | `17b574f7fd0bbec6edef976eb864b40fcd78a45e5682ce6c8939c6820354b0f3` |
| `climate_spring_held_out` | 5 | P0 | 1 | none | `bdb22c4f97beaa2f8b2c7e10fdbf17d9ae3833ea4f782f5d99ccc3e64a90d405` |
| `climate_spring_held_out` | 6 | P1 | 1 | none | `781a58da7686ff8c0fe35775dd20ade691b4620bcbea4a0f041f4eff1acb0137` |
| `climate_spring_held_out` | 7 | P2 | 1 | none | `a2adb302941eca592ef79b857796f4dec4b983881317d14b88254cde6ff1a6d9` |
| `climate_spring_held_out` | 8 | P3 | 1 | none | `7407377db6fd20d9893b4970642a6e78f9da8bd2dc3c3b2328a253499816fa3e` |
| `climate_spring_held_out` | 9 | P4 | 1 | none | `0b614e59eb94eb9abaa8b7a813a2f59b4a12cbd6f45d0ed5989934aa0b797768` |
| `climate_spring_held_out` | 10 | P0 | 2 | none | `cbed2b36b08964b58211b4b9ea1df96d6f6049b6532ac53a27f6b0a7d8d84553` |
| `climate_spring_held_out` | 11 | P1 | 2 | none | `66c20f41aee528977e4cabed02ed016baaeaa134410c8dfae8adb35aec63050f` |
| `climate_spring_held_out` | 12 | P2 | 2 | none | `4a9583af4bbb74a3fe71a529f915e22637d646089073d6b5465ff038a54a6086` |
| `climate_spring_held_out` | 13 | P3 | 2 | none | `bec8c939c4b28bbf8a2185bfcb10bf0161b66e0de2e87527f849f52959bbbc6c` |
| `climate_spring_held_out` | 14 | P4 | 2 | none | `3a5a8586323cfb7eab5aacd9e86eca66ccdece1eaa6369de337408bda3ac16b2` |
| `climate_spring_held_out` | 15 | P0 | 3 | none | `64a24d33833a3c6b1a2f6b8d87d09bb15db76ab9ef0c44887754e8494e014e60` |
| `climate_spring_held_out` | 16 | P1 | 3 | none | `efab427da6b8359d0217b6cc9f0ec33e9691914b34e366d45e99576722900e9c` |
| `climate_spring_held_out` | 17 | P2 | 3 | none | `cd149c83f82ec2d4bace16956617c1670f62818f6823179cdf46d4c035ec874e` |
| `climate_spring_held_out` | 18 | P3 | 3 | none | `3e5fe0241046cf5d33a7a56a12e9fa2635569356589bfc6f5a37f90b66423144` |
| `climate_spring_held_out` | 19 | P4 | 3 | none | `e517f0bf5643a84250b36a888994a0c1cdb933291b998be6470585ebe7552bcc` |
| `climate_spring_held_out` | 20 | P0 | 4 | none | `8e439cbafdd41ec08177c57cb9861259b7b7f4b1821a60f51b8dde667ec9d732` |
| `climate_spring_held_out` | 21 | P1 | 4 | none | `b87ae40fbc4c78ee1602bf333c1696df516a561547eaa09d4c4bdc8bdbc64e14` |
| `climate_spring_held_out` | 22 | P2 | 4 | none | `06dd696050d6dde995a08fe26e6d417605dd3bdf8657e475b7a0e3faf1528567` |
| `climate_spring_held_out` | 23 | P3 | 4 | none | `3fcd76301da0faa64e08cd2859e505fd0c86b2e98ad3018fbde90055a05c829e` |
| `climate_spring_held_out` | 24 | P4 | 4 | none | `7f0cec55cd07bf28fbdcb2d8f7ca72c18d6d55ae27fd51cac3a1b5b0cdeb2bf8` |
| `climate_spring_held_out` | 25 | P0 | 5 | none | `7c71bd43508fe954e293970b9b8b241e3109ae5ded52a57e5784681918875a65` |
| `climate_spring_held_out` | 26 | P1 | 5 | none | `f4b9f584493eda5774b882e96f873d312889c9ecd9107f5aa233a101a6af0413` |
| `climate_spring_held_out` | 27 | P2 | 5 | none | `09a9952384d9ca6b1300da5d7eeadcb4cd01977fa4ea015967e9717e24d85b98` |
| `climate_spring_held_out` | 28 | P3 | 5 | none | `c4da7c7c97d57957ce9530d0cf4b608ef36c2475397762e88b2788efa8d69f53` |
| `climate_spring_held_out` | 29 | P4 | 5 | none | `baeb2c86cf34371782dbf974aa543301e2d929885cef59fdeb1b2c15a812bcbf` |
| `climate_spring_held_out` | 30 | P0 | 6 | none | `10208778e8ea3c6109821c57521c477d75f6b170eb51783baca1ec6ad40ce80a` |
| `climate_spring_held_out` | 31 | P1 | 6 | none | `52c76b10f5960b031d847e66ee3acca17cbedd7a098c0e185ae40de2b9c38820` |
| `climate_spring_held_out` | 32 | P2 | 6 | none | `42a794176fb96562614b96fbe5accd750be3b64bf2571da6af39ff477cb3d77c` |
| `climate_spring_held_out` | 33 | P3 | 6 | none | `68a2e4e1f39ef15007d90f90e7fcac8c688ea0065ef16351047a07d0aaaff49f` |
| `climate_spring_held_out` | 34 | P4 | 6 | none | `7dec468cfcdd36f622a2533e46bb9a0ac768f56a29c52f27be9935990889e24a` |
| `climate_spring_held_out` | 35 | P0 | 7 | none | `052812ceba0181a1d86dbe6c978afe64eea2aeebf3ea73e5566e55fdd6fcc1a0` |
| `climate_spring_held_out` | 36 | P1 | 7 | none | `9b136c48a9b5e66f728e1d137c935c430e47456d79f991b571d05a5bab021186` |
| `climate_spring_held_out` | 37 | P2 | 7 | none | `69f468ccd1cd0e8043dd9492ffef2365475296847e1c0953bebc55622374e76b` |
| `climate_spring_held_out` | 38 | P3 | 7 | none | `946c3572a8c7fb9c25652a749a24b43f39df74ddf1e8137024149cdb9d7d7162` |
| `climate_spring_held_out` | 39 | P4 | 7 | none | `61a6ecbf10a0c2250ee3ab044afb609fc00a473a487c5583b69ea45155fad201` |
| `climate_spring_held_out` | 40 | P0 | 8 | none | `07013a4540f1d93e625b038a149d7a661b1fc0dfacf005a646306c1ec70d50ca` |
| `climate_spring_held_out` | 41 | P1 | 8 | none | `b7d6ebfb8c490f0cc26362a843d0ba8bc7b195af84bb48740ea8798aae40793b` |
| `climate_spring_held_out` | 42 | P2 | 8 | none | `9ed0a617ace819ace78943aa015a0388809064508577e8c16c40de61861991e3` |
| `climate_spring_held_out` | 43 | P3 | 8 | none | `6008b7e37fc9386abeee3b8dec0dbdc6ffaa2c1187a87fdd6693244db1bd1b0f` |
| `climate_spring_held_out` | 44 | P4 | 8 | none | `c64eb725667823506049702f97060685a88d9898cfb851d1d457d241dcc63e92` |
| `climate_spring_held_out` | 45 | P0 | 9 | none | `f0b10c74287022a58d1962c99a7db21713ccfc1fbabb0c2df3b9ee415f885a17` |
| `climate_spring_held_out` | 46 | P1 | 9 | none | `783102765d26f28fd47f7bcda24445be8edde06630b6800e907320ae52b237a7` |
| `climate_spring_held_out` | 47 | P2 | 9 | none | `b44f4a54faac19e5326472d59774f48882f02dba33a748082fc515ad5c6b9a6a` |
| `climate_spring_held_out` | 48 | P3 | 9 | none | `6ea64d9bf9e1987b014c041a7e891727c9299d21a3c515cbe147a7e9adf840f2` |
| `climate_spring_held_out` | 49 | P4 | 9 | none | `2151b5c973f5a3fd4d7e6c5630fff92036d5aca8bba9be580b4a0deecb0596a6` |
| `climate_spring_held_out_loops` | 0 | controller-loops | 0 | none | `d5c055226ef06b9650655207f377c87f1e4d8381cee6afb455d05b501e6ca282` |
| `climate_spring_held_out_loops` | 1 | controller-loops | 1 | none | `156ddd742fec72201d22ae7028b05f5ab05a56c57d1e3b6c4af05ef2dd896fdd` |
| `climate_spring_held_out_loops` | 2 | controller-loops | 2 | none | `04cce7c6ae48b8a35a4fa832a584b0b21f834ac8ebf7ba0d739b57d691ac0463` |
| `climate_spring_held_out_loops` | 3 | controller-loops | 3 | none | `395899bb172f442fdd554ef51ade2b78500c719a6b9e78f600eaf04d4ccf18e7` |
| `climate_spring_held_out_loops` | 4 | controller-loops | 4 | none | `279fe6f02487b0441d08dc98df51dad77d44165188ec5d931503d789c03a4ee6` |
| `climate_spring_held_out_loops` | 5 | controller-loops | 5 | none | `59ee95d3997f750bb621811529c62b46bb7760ab1b00a64be0c103997be065db` |
| `climate_spring_held_out_loops` | 6 | controller-loops | 6 | none | `bc6cd40a81e52eebd88f3a15ec525d4d78daba4e4f8033963a4332d6f0890eab` |
| `climate_spring_held_out_loops` | 7 | controller-loops | 7 | none | `106396afac079ed252c078e9ab71c31ac83d12f57cce8dfe332977d3dcd62117` |
| `climate_spring_held_out_loops` | 8 | controller-loops | 8 | none | `14b39bf148fd6a949372a0b47b212385a89802f9e53dc5a1927695792fcf392b` |
| `climate_spring_held_out_loops` | 9 | controller-loops | 9 | none | `318c7692bf2e6c363c9260ee74c7eee293ea940d20a5bc19c6b3ad1d074605e6` |
| `climate_spring_held_out_nmpc` | 0 | economic-nmpc | 0 | none | `d932fa153672b543418fc25fce0ac31ed601ed43f637f8b94dc5d82d82dca066` |
| `climate_spring_held_out_nmpc` | 1 | economic-nmpc | 1 | none | `07b555040bd93fa7fcb7ca6dab5670f40eaf5c24212c8d69d3b489c1b1899f3e` |
| `climate_spring_held_out_nmpc` | 2 | economic-nmpc | 2 | none | `d0ba9b0d4324906e3a7883ef7ee65e7730d1c92fcfadb874d8faaa87817fafe4` |
| `climate_spring_held_out_nmpc` | 3 | economic-nmpc | 3 | none | `e7c0298716cde1754c86c9f53a078aebab6834dd1f23fb5d0fe3c0a88f0e025f` |
| `climate_spring_held_out_nmpc` | 4 | economic-nmpc | 4 | none | `3a9e26acd184f3d0273279d574ff716025055f108c0b1d467fb2ede63434343c` |
| `climate_spring_held_out_nmpc` | 5 | economic-nmpc | 5 | none | `dd6bcf109315d82d9ec8f6defa70c45f5a91a21f77d266e2b029b62eeffcefe6` |
| `climate_spring_held_out_nmpc` | 6 | economic-nmpc | 6 | none | `a32ab6d8c9d8a78a9e5c7c414056d3f4eb4d9aabba728792e9f6a0fe0aeadf30` |
| `climate_spring_held_out_nmpc` | 7 | economic-nmpc | 7 | none | `8bb6ffd2ea719f44a36d72a8cf3e14b73411be0698d6a5b77c8f74df6a70c5bb` |
| `climate_spring_held_out_nmpc` | 8 | economic-nmpc | 8 | none | `e1f8e3861bc5c6e63cea4436e664f79becdd0424f4dd41987b5a4dcdc0b976f1` |
| `climate_spring_held_out_nmpc` | 9 | economic-nmpc | 9 | none | `88695501a26744f14b4076a2e8ab291b093a0fda7027bc81f7f6ec2b9637cf68` |

## Experiments and software

| Experiment | File SHA-256 | Reference | Episodes | Decisions | Their time (s) |
| --- | --- | --- | --- | --- | --- |
| `climate_spring_held_out` | `cd830c333dd824d2ba134290bc6c1141c1edf34699586aa89f1b8596db14a477` | none | 50 | 342720 | 23.31 |
| `climate_spring_held_out_loops` | `5662c09fa412b7f534faf2975e2b1173c40e324494c765ce3800dccae06d1fa2` | controller-loops | 10 | 1680 | 0.02181 |
| `climate_spring_held_out_nmpc` | `e4b774cd427ca75ec61499d1b02c5aeeb6a4aad715ea854a606b52c753b06ad8` | economic-nmpc | 10 | 100800 | 4295 |

`climate_spring_held_out` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c.

`climate_spring_held_out_loops` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c.

`climate_spring_held_out_nmpc` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit 7f89f80c.

The runner records no wall time for an experiment: the decisions' time is the policies' own, on the runner's timer.
