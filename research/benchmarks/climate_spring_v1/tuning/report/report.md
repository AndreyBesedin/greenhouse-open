# Benchmark `climate-spring`, version 1: a report

- **Benchmark:** `climate-spring` version 1, SHA-256 `80bf2cab33524d5cf62cb6a37916c8b01052abaf7bdcf5e23e9959d00acbf6c6`.
- **Scored:** each episode on the benchmark itself.
- **Conditions:** 4 of the benchmark's tuning conditions, the same for every experiment: 0, seed 1, its scenario's weather; 1, seed 2, its scenario's weather; 2, seed 3, its scenario's weather; 3, seed 4, its scenario's weather.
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

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `executed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 898 | 820 | 954 | 814 | 871.5 |
| P2 | 4974 | 4980 | 6145 | 4992 | 5273 |
| P3 | 9663 | 1.116e+04 | 1.075e+04 | 1.089e+04 | 1.062e+04 |
| P4 | 1.121e+04 | 1.266e+04 | 1.24e+04 | 1.23e+04 | 1.214e+04 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 8512 | 8802 | 1.077e+04 | 8453 | 9134 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -9663 | -1.116e+04 | -1.075e+04 | -1.089e+04 | -1.062e+04 | -1.106e+04 to -9969 | 4 |
| P1 | -8765 | -1.034e+04 | -9798 | -1.007e+04 | -9745 | -1.021e+04 to -9092 | 4 |
| P2 | -4689 | -6183 | -4607 | -5895 | -5344 | -6039 to -4648 | 4 |
| P4 | 1545 | 1492 | 1644 | 1416 | 1524 | 1448 to 1606 | 4 |

### `actions-by-status` v1, of `failed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `late` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `missed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `refused` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `superseded` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `actions-by-status` v1, of `unconfirmed` (actions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `decision-time-largest` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 2.159e-05 | 3.03e-05 | 1.63e-05 | 2.839e-05 | 2.415e-05 |
| P1 | 8.701e-05 | 0.0001216 | 0.0001098 | 0.0002062 | 0.0001311 |
| P2 | 0.0003218 | 0.0002378 | 0.0001986 | 0.0002296 | 0.0002469 |
| P3 | 0.0002262 | 0.0002508 | 0.000402 | 0.0002784 | 0.0002893 |
| P4 | 0.0003212 | 0.0002673 | 0.0002584 | 0.000304 | 0.0002877 |
| controller-loops (privileged) | 5.102e-05 | 3.946e-05 | 2.637e-05 | 2.661e-05 | 3.587e-05 |
| economic-nmpc (oracle) | 3.936 | 4.073 | 6.605 | 4.562 | 4.794 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -0.0002046 | -0.0002205 | -0.0003857 | -0.00025 | -0.0002652 | -0.0003444 to -0.0002125 | 4 |
| P1 | -0.0001391 | -0.0001292 | -0.0002921 | -7.226e-05 | -0.0001582 | -0.0002514 to -8.898e-05 | 4 |
| P2 | 9.565e-05 | -1.304e-05 | -0.0002034 | -4.877e-05 | -4.24e-05 | -0.0001558 to 5.954e-05 | 4 |
| P4 | 9.508e-05 | 1.647e-05 | -0.0001435 | 2.554e-05 | -1.609e-06 | -0.0001013 to 7.543e-05 | 4 |

### `decision-time-median` v1 (s)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 6.565e-06 | 6.5e-06 | 6.869e-06 | 6.866e-06 | 6.7e-06 |
| P1 | 1.193e-05 | 1.655e-05 | 1.918e-05 | 1.753e-05 | 1.63e-05 |
| P2 | 2.978e-05 | 3.579e-05 | 3.658e-05 | 2.839e-05 | 3.263e-05 |
| P3 | 5.908e-05 | 5.929e-05 | 5.988e-05 | 6.146e-05 | 5.992e-05 |
| P4 | 7.96e-05 | 8.263e-05 | 9.444e-05 | 8.17e-05 | 8.459e-05 |
| controller-loops (privileged) | 1.429e-05 | 1.446e-05 | 1.494e-05 | 1.333e-05 | 1.425e-05 |
| economic-nmpc (oracle) | 6.907e-05 | 6.844e-05 | 7.117e-05 | 6.997e-05 | 6.966e-05 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -5.252e-05 | -5.279e-05 | -5.301e-05 | -5.459e-05 | -5.322e-05 | -5.414e-05 to -5.264e-05 | 4 |
| P1 | -4.715e-05 | -4.274e-05 | -4.069e-05 | -4.393e-05 | -4.363e-05 | -4.605e-05 to -4.15e-05 | 4 |
| P2 | -2.931e-05 | -2.349e-05 | -2.329e-05 | -3.307e-05 | -2.729e-05 | -3.119e-05 to -2.339e-05 | 4 |
| P4 | 2.052e-05 | 2.334e-05 | 3.456e-05 | 2.025e-05 | 2.467e-05 | 2.038e-05 to 3.105e-05 | 4 |

### `decisions-skipped` v1 (decisions)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `device-level-hours` v1, of `fan_left` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 | 4.129 to 5.246 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `device-level-hours` v1, of `fan_right` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 | 4.129 to 5.246 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `device-level-hours` v1, of `heater` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 5.264 | 4.806 | 5.764 | 4.819 | 5.163 |
| P2 | 4.772 | 4.261 | 5.369 | 4.372 | 4.694 |
| P3 | 5.91 | 5.387 | 6.572 | 5.482 | 5.838 |
| P4 | 5.291 | 4.785 | 5.924 | 4.853 | 5.213 |
| controller-loops (privileged) | 4.633 | 4.069 | 5.352 | 4.156 | 4.552 |
| economic-nmpc (oracle) | 3.769 | 3.253 | 4.478 | 3.322 | 3.706 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -5.91 | -5.387 | -6.572 | -5.482 | -5.838 | -6.299 to -5.434 | 4 |
| P1 | -0.6463 | -0.5817 | -0.8082 | -0.6622 | -0.6746 | -0.7677 to -0.6018 | 4 |
| P2 | -1.138 | -1.126 | -1.203 | -1.109 | -1.144 | -1.184 to -1.117 | 4 |
| P4 | -0.6193 | -0.6018 | -0.6476 | -0.6286 | -0.6243 | -0.6406 to -0.6085 | 4 |

### `device-level-hours` v1, of `roof_vent_1` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 |
| P3 | 2.539 | 3.235 | 2.158 | 2.582 | 2.628 |
| P4 | 3.818 | 4.906 | 3.358 | 4.067 | 4.037 |
| controller-loops (privileged) | 3.542 | 4.46 | 2.967 | 3.705 | 3.669 |
| economic-nmpc (oracle) | 5.47 | 6.946 | 4.122 | 5.846 | 5.596 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | 1.786 | 2.318 | 1.775 | 2.177 | 2.014 | 1.781 to 2.247 | 4 |
| P4 | 1.279 | 1.672 | 1.2 | 1.485 | 1.409 | 1.239 to 1.578 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_1'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_1'.

### `device-level-hours` v1, of `roof_vent_2` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 |
| P3 | 2.539 | 3.235 | 2.158 | 2.582 | 2.628 |
| P4 | 3.818 | 4.906 | 3.358 | 4.067 | 4.037 |
| controller-loops (privileged) | 3.542 | 4.46 | 2.967 | 3.705 | 3.669 |
| economic-nmpc (oracle) | 5.47 | 6.946 | 4.122 | 5.846 | 5.596 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | 1.786 | 2.318 | 1.775 | 2.177 | 2.014 | 1.781 to 2.247 | 4 |
| P4 | 1.279 | 1.672 | 1.2 | 1.485 | 1.409 | 1.239 to 1.578 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_2'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_2'.

### `device-level-hours` v1, of `roof_vent_3` (h d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 4.325 | 5.553 | 3.933 | 4.758 | 4.642 |
| P3 | 2.539 | 3.235 | 2.158 | 2.582 | 2.628 |
| P4 | 3.818 | 4.906 | 3.358 | 4.067 | 4.037 |
| controller-loops (privileged) | 3.542 | 4.46 | 2.967 | 3.705 | 3.669 |
| economic-nmpc (oracle) | 5.47 | 6.946 | 4.122 | 5.846 | 5.596 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | 1.786 | 2.318 | 1.775 | 2.177 | 2.014 | 1.781 to 2.247 | 4 |
| P4 | 1.279 | 1.672 | 1.2 | 1.485 | 1.409 | 1.239 to 1.578 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 1 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 10 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 11 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 15 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 16 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 5 gives no value of 'device-level-hours' for 'roof_vent_3'; episode 6 gives no value of 'device-level-hours' for 'roof_vent_3'.

### `device-switches` v1, of `fan_left` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 | 86.67 to 109 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `device-switches` v1, of `fan_right` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 | 86.67 to 109 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `device-switches` v1, of `heater` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 126.5 | 115.3 | 138.3 | 115.7 | 124 |
| P2 | 280 | 256.7 | 297.5 | 260.3 | 273.6 |
| P3 | 616.2 | 608 | 599 | 619.3 | 610.6 |
| P4 | 596.2 | 575.5 | 573.8 | 585 | 582.6 |
| controller-loops (privileged) | 1087 | 1018 | 1168 | 1034 | 1077 |
| economic-nmpc (oracle) | 530.8 | 502.3 | 569.2 | 502 | 526.1 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -616.2 | -608 | -599 | -619.3 | -610.6 | -617.8 to -603.3 | 4 |
| P1 | -489.7 | -492.7 | -460.7 | -503.7 | -486.7 | -500.2 to -468.7 | 4 |
| P2 | -336.2 | -351.3 | -301.5 | -359 | -337 | -355.2 to -314 | 4 |
| P4 | -20 | -32.5 | -25.17 | -34.33 | -28 | -33.42 to -22.58 | 4 |

### `device-switches` v1, of `roof_vent_1` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 |
| P3 | 241.5 | 327.7 | 315 | 303.2 | 296.8 |
| P4 | 322.7 | 410.2 | 401 | 383 | 379.2 |
| controller-loops (privileged) | 68.67 | 98 | 101 | 69.67 | 84.33 |
| economic-nmpc (oracle) | 231 | 233.8 | 328 | 247 | 260 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | -156.2 | -239.7 | -199 | -210.2 | -201.2 | -229.5 to -169.7 | 4 |
| P4 | 81.17 | 82.5 | 86 | 79.83 | 82.38 | 80.5 to 84.79 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_1'; episode 1 gives no value of 'device-switches' for 'roof_vent_1'; episode 10 gives no value of 'device-switches' for 'roof_vent_1'; episode 11 gives no value of 'device-switches' for 'roof_vent_1'; episode 15 gives no value of 'device-switches' for 'roof_vent_1'; episode 16 gives no value of 'device-switches' for 'roof_vent_1'; episode 5 gives no value of 'device-switches' for 'roof_vent_1'; episode 6 gives no value of 'device-switches' for 'roof_vent_1'.

### `device-switches` v1, of `roof_vent_2` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 |
| P3 | 241.5 | 327.7 | 315 | 303.2 | 296.8 |
| P4 | 322.7 | 410.2 | 401 | 383 | 379.2 |
| controller-loops (privileged) | 68.67 | 98 | 101 | 69.67 | 84.33 |
| economic-nmpc (oracle) | 231 | 233.8 | 328 | 247 | 260 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | -156.2 | -239.7 | -199 | -210.2 | -201.2 | -229.5 to -169.7 | 4 |
| P4 | 81.17 | 82.5 | 86 | 79.83 | 82.38 | 80.5 to 84.79 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_2'; episode 1 gives no value of 'device-switches' for 'roof_vent_2'; episode 10 gives no value of 'device-switches' for 'roof_vent_2'; episode 11 gives no value of 'device-switches' for 'roof_vent_2'; episode 15 gives no value of 'device-switches' for 'roof_vent_2'; episode 16 gives no value of 'device-switches' for 'roof_vent_2'; episode 5 gives no value of 'device-switches' for 'roof_vent_2'; episode 6 gives no value of 'device-switches' for 'roof_vent_2'.

### `device-switches` v1, of `roof_vent_3` (switches d⁻¹)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c |
| P1 | n/c | n/c | n/c | n/c | n/c |
| P2 | 85.33 | 88 | 116 | 93 | 95.58 |
| P3 | 241.5 | 327.7 | 315 | 303.2 | 296.8 |
| P4 | 322.7 | 410.2 | 401 | 383 | 379.2 |
| controller-loops (privileged) | 68.67 | 98 | 101 | 69.67 | 84.33 |
| economic-nmpc (oracle) | 231 | 233.8 | 328 | 247 | 260 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P1 | n/c | n/c | n/c | n/c | n/c | none | 4 |
| P2 | -156.2 | -239.7 | -199 | -210.2 | -201.2 | -229.5 to -169.7 | 4 |
| P4 | 81.17 | 82.5 | 86 | 79.83 | 82.38 | 80.5 to 84.79 | 4 |

n/c, not comparable: episode 0 gives no value of 'device-switches' for 'roof_vent_3'; episode 1 gives no value of 'device-switches' for 'roof_vent_3'; episode 10 gives no value of 'device-switches' for 'roof_vent_3'; episode 11 gives no value of 'device-switches' for 'roof_vent_3'; episode 15 gives no value of 'device-switches' for 'roof_vent_3'; episode 16 gives no value of 'device-switches' for 'roof_vent_3'; episode 5 gives no value of 'device-switches' for 'roof_vent_3'; episode 6 gives no value of 'device-switches' for 'roof_vent_3'.

### `heat-given` v1 (MJ m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 29.61 | 27.03 | 32.42 | 27.11 | 29.04 |
| P2 | 26.84 | 23.97 | 30.2 | 24.59 | 26.4 |
| P3 | 33.24 | 30.3 | 36.97 | 30.83 | 32.84 |
| P4 | 29.76 | 26.92 | 33.33 | 27.3 | 29.33 |
| controller-loops (privileged) | 26.06 | 22.89 | 30.1 | 23.38 | 25.61 |
| economic-nmpc (oracle) | 21.2 | 18.3 | 25.19 | 18.69 | 20.84 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | -33.24 | -30.3 | -36.97 | -30.83 | -32.84 | -35.43 to -30.57 | 4 |
| P1 | -3.635 | -3.272 | -4.546 | -3.725 | -3.795 | -4.318 to -3.385 | 4 |
| P2 | -6.401 | -6.334 | -6.765 | -6.241 | -6.435 | -6.657 to -6.281 | 4 |
| P4 | -3.484 | -3.385 | -3.643 | -3.536 | -3.512 | -3.603 to -3.423 | 4 |

### `hours-humidity-above-limit` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 14.75 | 16.32 | 17.42 | 16.75 | 16.31 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 14.75 | 16.32 | 17.42 | 16.75 | 16.31 | 15.25 to 17.14 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `hours-temperature-outside-band-by-day` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 44.03 | 50.37 | 49.43 | 47.12 | 47.74 |
| P1 | 40.03 | 46.9 | 45.88 | 43.57 | 44.1 |
| P2 | 8.317 | 7.05 | 3.233 | 5.9 | 6.125 |
| P3 | 18.27 | 24.88 | 15.77 | 18.93 | 19.46 |
| P4 | 14.85 | 15.12 | 9.25 | 13.28 | 13.12 |
| controller-loops (privileged) | 5.783 | 4.9 | 0.2667 | 3.633 | 3.646 |
| economic-nmpc (oracle) | 15.62 | 12.43 | 9.333 | 12.03 | 12.35 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 25.77 | 25.48 | 33.67 | 28.18 | 28.27 | 25.62 to 31.69 | 4 |
| P1 | 21.77 | 22.02 | 30.12 | 24.63 | 24.63 | 21.89 to 28.09 | 4 |
| P2 | -9.95 | -17.83 | -12.53 | -13.03 | -13.34 | -16.51 to -10.72 | 4 |
| P4 | -3.417 | -9.767 | -6.517 | -5.65 | -6.338 | -8.737 to -4.192 | 4 |

### `hours-temperature-outside-band-by-night` v1 (h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 67.23 | 66.22 | 67.42 | 66.35 | 66.8 |
| P1 | 30.52 | 30.73 | 28.22 | 31.25 | 30.18 |
| P2 | 16.6 | 15.22 | 18.48 | 15.03 | 16.33 |
| P3 | 2.667 | 2.767 | 1.733 | 2.733 | 2.475 |
| P4 | 0.95 | 0.5333 | 0.55 | 0.5 | 0.6333 |
| controller-loops (privileged) | 0.4667 | 0.2833 | 0 | 0.35 | 0.275 |
| economic-nmpc (oracle) | 61.83 | 61.57 | 62.42 | 61.95 | 61.94 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 64.57 | 63.45 | 65.68 | 63.62 | 64.33 | 63.53 to 65.17 | 4 |
| P1 | 27.85 | 27.97 | 26.48 | 28.52 | 27.7 | 26.85 to 28.35 | 4 |
| P2 | 13.93 | 12.45 | 16.75 | 12.3 | 13.86 | 12.38 to 15.68 | 4 |
| P4 | -1.717 | -2.233 | -1.183 | -2.233 | -1.842 | -2.233 to -1.446 | 4 |

### `humidity-above-limit` v1 (%·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 23.55 | 31.77 | 33.23 | 28.31 | 29.21 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 23.55 | 31.77 | 33.23 | 28.31 | 29.21 | 25.6 to 32.5 | 4 |
| P1 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P2 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |
| P4 | 0 | 0 | 0 | 0 | 0 | 0 to 0 | 4 |

### `priced-score` v1 (currency m⁻²)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 17.43 | 16.88 | 19.46 | 15.84 | 17.4 |
| P1 | 6.446 | 7.43 | 6.163 | 6.303 | 6.586 |
| P2 | 1.335 | 1.03 | 1.257 | 0.995 | 1.154 |
| P3 | 1.343 | 1.216 | 1.104 | 1.115 | 1.194 |
| P4 | 1.217 | 0.9719 | 1.046 | 0.9464 | 1.045 |
| controller-loops (privileged) | 0.93 | 0.6848 | 0.7621 | 0.6488 | 0.7564 |
| economic-nmpc (oracle) | 1.355 | 1.096 | 1.218 | 1.06 | 1.182 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 16.09 | 15.67 | 18.36 | 14.73 | 16.21 | 15.07 to 17.69 | 4 |
| P1 | 5.104 | 6.214 | 5.059 | 5.188 | 5.391 | 5.081 to 5.936 | 4 |
| P2 | -0.007703 | -0.1862 | 0.1532 | -0.1201 | -0.04019 | -0.1531 to 0.08489 | 4 |
| P4 | -0.1259 | -0.2439 | -0.05782 | -0.1687 | -0.1491 | -0.2144 to -0.08553 | 4 |

### `temperature-outside-band-by-day` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 204.6 | 229.1 | 196.5 | 193 | 205.8 |
| P1 | 151.4 | 187.8 | 141.8 | 148 | 157.2 |
| P2 | 10.66 | 4.979 | 2.247 | 3.333 | 5.304 |
| P3 | 14.93 | 13.9 | 5.226 | 9.86 | 10.98 |
| P4 | 15.36 | 9.763 | 6.933 | 8.569 | 10.16 |
| controller-loops (privileged) | 8.883 | 3.571 | 0.239 | 1.908 | 3.65 |
| economic-nmpc (oracle) | 10.86 | 5.07 | 2.128 | 3.54 | 5.4 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 189.6 | 215.2 | 191.2 | 183.2 | 194.8 | 185.2 to 208.8 | 4 |
| P1 | 136.5 | 173.9 | 136.6 | 138.1 | 146.3 | 136.6 to 164.6 | 4 |
| P2 | -4.273 | -8.925 | -2.979 | -6.527 | -5.676 | -7.762 to -3.626 | 4 |
| P4 | 0.4282 | -4.141 | 1.707 | -1.291 | -0.8244 | -2.999 to 1.067 | 4 |

### `temperature-outside-band-by-night` v1 (K·h)

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 372.5 | 328.3 | 446.8 | 330.3 | 369.5 |
| P1 | 38.72 | 37.3 | 36.48 | 39.47 | 37.99 |
| P2 | 11.41 | 9.306 | 14.41 | 9.272 | 11.1 |
| P3 | 2.045 | 1.291 | 0.6687 | 1.531 | 1.384 |
| P4 | 0.3339 | 0.131 | 0.08012 | 0.1551 | 0.175 |
| controller-loops (privileged) | 0.3326 | 0.1236 | 0 | 0.1755 | 0.1579 |
| economic-nmpc (oracle) | 16.57 | 16.17 | 17.43 | 16.18 | 16.59 |

Less P3's, paired by condition:

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean | 95 % interval | Conditions |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P0 | 370.4 | 327 | 446.2 | 328.8 | 368.1 | 327.9 to 416.8 | 4 |
| P1 | 36.68 | 36.01 | 35.82 | 37.94 | 36.61 | 35.91 to 37.45 | 4 |
| P2 | 9.368 | 8.014 | 13.74 | 7.741 | 9.716 | 7.878 to 12.31 | 4 |
| P4 | -1.711 | -1.16 | -0.5885 | -1.376 | -1.209 | -1.573 to -0.7853 | 4 |

## Feasibility

An episode meets a constraint when how far outside its bounds it went, integrated, is within the benchmark's tolerance. Each episode that does not is named here, and kept in every other table.

### `air-temperature-by-day`: `temperature-outside-band-by-day` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 4 | 0 |
| P1 | 0 | 4 | 0 |
| P2 | 3 | 1 | 0 |
| P3 | 1 | 3 | 0 |
| P4 | 0 | 4 | 0 |
| controller-loops (privileged) | 3 | 1 | 0 |
| economic-nmpc (oracle) | 3 | 1 | 0 |

Not met:

- P0: episode 0 of `climate_spring_tuning` (condition 0, seed none), 204.6 K·h
- P0: episode 5 of `climate_spring_tuning` (condition 1, seed none), 229.1 K·h
- P0: episode 10 of `climate_spring_tuning` (condition 2, seed none), 196.5 K·h
- P0: episode 15 of `climate_spring_tuning` (condition 3, seed none), 193 K·h
- P1: episode 1 of `climate_spring_tuning` (condition 0, seed none), 151.4 K·h
- P1: episode 6 of `climate_spring_tuning` (condition 1, seed none), 187.8 K·h
- P1: episode 11 of `climate_spring_tuning` (condition 2, seed none), 141.8 K·h
- P1: episode 16 of `climate_spring_tuning` (condition 3, seed none), 148 K·h
- P2: episode 2 of `climate_spring_tuning` (condition 0, seed none), 10.66 K·h
- P3: episode 3 of `climate_spring_tuning` (condition 0, seed none), 14.93 K·h
- P3: episode 8 of `climate_spring_tuning` (condition 1, seed none), 13.9 K·h
- P3: episode 18 of `climate_spring_tuning` (condition 3, seed none), 9.86 K·h
- P4: episode 4 of `climate_spring_tuning` (condition 0, seed none), 15.36 K·h
- P4: episode 9 of `climate_spring_tuning` (condition 1, seed none), 9.763 K·h
- P4: episode 14 of `climate_spring_tuning` (condition 2, seed none), 6.933 K·h
- P4: episode 19 of `climate_spring_tuning` (condition 3, seed none), 8.569 K·h
- controller-loops: episode 0 of `climate_spring_tuning_loops` (condition 0, seed none), 8.883 K·h
- economic-nmpc: episode 0 of `climate_spring_tuning_nmpc` (condition 0, seed none), 10.86 K·h

### `air-temperature-by-night`: `temperature-outside-band-by-night` v1 within 6 K·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 0 | 4 | 0 |
| P1 | 0 | 4 | 0 |
| P2 | 0 | 4 | 0 |
| P3 | 4 | 0 | 0 |
| P4 | 4 | 0 | 0 |
| controller-loops (privileged) | 4 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 4 | 0 |

Not met:

- P0: episode 0 of `climate_spring_tuning` (condition 0, seed none), 372.5 K·h
- P0: episode 5 of `climate_spring_tuning` (condition 1, seed none), 328.3 K·h
- P0: episode 10 of `climate_spring_tuning` (condition 2, seed none), 446.8 K·h
- P0: episode 15 of `climate_spring_tuning` (condition 3, seed none), 330.3 K·h
- P1: episode 1 of `climate_spring_tuning` (condition 0, seed none), 38.72 K·h
- P1: episode 6 of `climate_spring_tuning` (condition 1, seed none), 37.3 K·h
- P1: episode 11 of `climate_spring_tuning` (condition 2, seed none), 36.48 K·h
- P1: episode 16 of `climate_spring_tuning` (condition 3, seed none), 39.47 K·h
- P2: episode 2 of `climate_spring_tuning` (condition 0, seed none), 11.41 K·h
- P2: episode 7 of `climate_spring_tuning` (condition 1, seed none), 9.306 K·h
- P2: episode 12 of `climate_spring_tuning` (condition 2, seed none), 14.41 K·h
- P2: episode 17 of `climate_spring_tuning` (condition 3, seed none), 9.272 K·h
- economic-nmpc: episode 0 of `climate_spring_tuning_nmpc` (condition 0, seed none), 16.57 K·h
- economic-nmpc: episode 1 of `climate_spring_tuning_nmpc` (condition 1, seed none), 16.17 K·h
- economic-nmpc: episode 2 of `climate_spring_tuning_nmpc` (condition 2, seed none), 17.43 K·h
- economic-nmpc: episode 3 of `climate_spring_tuning_nmpc` (condition 3, seed none), 16.18 K·h

### `air-humidity`: `humidity-above-limit` v1 within 36 %·h

| Policy | Met | Not met | Not comparable |
| --- | --- | --- | --- |
| P0 | 4 | 0 | 0 |
| P1 | 4 | 0 | 0 |
| P2 | 4 | 0 | 0 |
| P3 | 4 | 0 | 0 |
| P4 | 4 | 0 | 0 |
| controller-loops (privileged) | 4 | 0 | 0 |
| economic-nmpc (oracle) | 4 | 0 | 0 |

## Trade-off: heat given against hours outside the band

Each policy's `heat-given` v1 against its hours outside the band, `hours-temperature-outside-band-by-day` v1 and `hours-temperature-outside-band-by-night` v1 summed, each a mean over the conditions. On the front: no other matched policy has as little of both and less of one.

| Policy | Heat given | Hours outside | On the front |
| --- | --- | --- | --- |
| P0 | 0 | 114.5 | yes |
| P1 | 29.04 | 74.28 | no |
| P2 | 26.4 | 22.46 | yes |
| P3 | 32.84 | 21.94 | no |
| P4 | 29.33 | 13.76 | yes |
| controller-loops (privileged) | 25.61 | 3.921 | not compared |
| economic-nmpc (oracle) | 20.84 | 74.3 | not compared |

## Priced ranking

### `priced-score` v1 (currency m⁻²)

Worked out again from the measures it weighs, at the benchmark's prices, its penalty prices (`temperature-by-day-penalty`, `temperature-by-night-penalty`, `humidity-penalty`) at half, as stated and double, and its other prices as stated; each a mean over the conditions, ranked the least first. Its penalties are a convention the benchmark states, not a loss a greenhouse measured; it is shown beside the measures it weighs, never in their place.

| Policy | ×0.5 | ×0.5 rank | ×1 | ×1 rank | ×2 | ×2 rank |
| --- | --- | --- | --- | --- | --- | --- |
| P0 | 8.702 | 5 | 17.4 | 5 | 34.81 | 5 |
| P1 | 3.657 | 4 | 6.586 | 4 | 12.44 | 4 |
| P2 | 0.9082 | 2 | 1.154 | 2 | 1.646 | 3 |
| P3 | 1.009 | 3 | 1.194 | 3 | 1.565 | 2 |
| P4 | 0.8904 | 1 | 1.045 | 1 | 1.355 | 1 |
| controller-loops (privileged) | 0.6993 | — | 0.7564 | — | 0.8707 | — |
| economic-nmpc (oracle) | 0.8526 | — | 1.182 | — | 1.842 | — |

The ranking turns on the penalty prices:

- ×2: P2 ranks 3, 2 at the stated prices
- ×2: P3 ranks 2, 3 at the stated prices

| Price | Value | Unit | A convention | Source | Date |
| --- | --- | --- | --- | --- | --- |
| `heat` | 0.02508 | EUR MJ⁻¹ | no | Eurostat, Gas prices for non-household consumers - bi-annual data (from 2007 onwards), nrg_pc_203: the Netherlands, consumption from 10 000 to 99 999 GJ (band I3), excluding VAT and other recoverable taxes and levies, the first half of 2026 | 2026-10-19 |
| `temperature-by-day-penalty` | 0.03 | EUR m⁻² (K·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |
| `temperature-by-night-penalty` | 0.03 | EUR m⁻² (K·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |
| `humidity-penalty` | 0.005 | EUR m⁻² (%·h)⁻¹ | yes | A convention of this benchmark's, not a loss a greenhouse measured | 2026-11-30 |

## Predictions, never compared

What the benchmark reports alone, such as the crop model's harvest: shown for each policy, never compared, ranked or priced.

### `harvest` v1 (g m⁻²): the crop model's prediction

| Policy | Condition 0 | Condition 1 | Condition 2 | Condition 3 | Mean |
| --- | --- | --- | --- | --- | --- |
| P0 | 0 | 0 | 0 | 0 | 0 |
| P1 | 0 | 0 | 0 | 0 | 0 |
| P2 | 0 | 0 | 0 | 0 | 0 |
| P3 | 0 | 0 | 0 | 0 | 0 |
| P4 | 0 | 0 | 0 | 0 | 0 |
| controller-loops (privileged) | 0 | 0 | 0 | 0 | 0 |
| economic-nmpc (oracle) | 0 | 0 | 0 | 0 | 0 |

## References

Each run as an experiment of its own, on the same conditions, as it departs from the benchmark in its scenario or its budget.

| Reference | Information | Description | Experiment |
| --- | --- | --- | --- |
| controller-loops | privileged | The house's own climate controller: its heating and venting loops, reading the house's true air rather than its sensors, set to hold the benchmark's bands. Run as the benchmark greenhouse with its loops, by a policy that keeps everything. | `climate_spring_tuning_loops` |
| economic-nmpc | oracle | A published economic controller, Panagopoulos et al. (2025), given the weather to come as it will be: every 15 minutes, its next 6 hours. | `climate_spring_tuning_nmpc` |

## Records

| Experiment | Episode | Policy | Condition | Seed | Record SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `climate_spring_tuning` | 0 | P0 | 0 | none | `c0dc91bfb9e0f74ee2914534a9f2a74e8b8031ff0dcfbbcf407e71ea5fbd5e17` |
| `climate_spring_tuning` | 1 | P1 | 0 | none | `87713fe677b3143d2b71b29e4edbc67ddf69e3f75328a4ac0f484c88771b3505` |
| `climate_spring_tuning` | 2 | P2 | 0 | none | `6fbdefa125530356d74ed95baec1fcbe72e2c61db2550798287e8bb97ab87c21` |
| `climate_spring_tuning` | 3 | P3 | 0 | none | `411ddadfc3d8fcba8edcaa8324bfa7d827bbdaacd5b57452e8b49f507eae861f` |
| `climate_spring_tuning` | 4 | P4 | 0 | none | `e9ace71edc7bfd231dee2949c5c6cd8d0ab025bf329a5984344f9cb8534bfcae` |
| `climate_spring_tuning` | 5 | P0 | 1 | none | `0ac1d476306aaa1b83e9728247be70ef0dfcef9b221c54fe53e60543d1afa36d` |
| `climate_spring_tuning` | 6 | P1 | 1 | none | `59bc5b2ff440e7124c41b8784311ac279edde14a51f5db50d3cff7239d18889b` |
| `climate_spring_tuning` | 7 | P2 | 1 | none | `8d21ba9e0613aeed33418d8b86a61b31c05f41d75c573358b0630989f4d2f476` |
| `climate_spring_tuning` | 8 | P3 | 1 | none | `20ddbdf36ca7609704a98597d30ee1dc315473bc9c6b68612e0450e889f34227` |
| `climate_spring_tuning` | 9 | P4 | 1 | none | `f25965bdc04131b83d8257b0bf3fa5e4435bbc8769e28bebc788111867a46f7b` |
| `climate_spring_tuning` | 10 | P0 | 2 | none | `034a11d77b4754e68d99accbcc6e462c64e56a7d17e5217c27ce56361211a11a` |
| `climate_spring_tuning` | 11 | P1 | 2 | none | `dcb5399600d71cab5272f2257bfdb79c1d5806dca2f3355631ae0b3b0aa5e1bd` |
| `climate_spring_tuning` | 12 | P2 | 2 | none | `a1dc331b40811e1e0a42d0a37179effaec3b01c16764c05652d208aea7095b2b` |
| `climate_spring_tuning` | 13 | P3 | 2 | none | `a6c04f0573c3fb4314ccebba63bd482dcfb54753dd6610d7c36a0bbfb3762285` |
| `climate_spring_tuning` | 14 | P4 | 2 | none | `a542353f78bda8a62b43b5da1593ad93a208526c8fc342f30897366a5c7c5a23` |
| `climate_spring_tuning` | 15 | P0 | 3 | none | `531106a40c79f48258faea13937a92c99ec18096831dce8381c5b8a75cbec15b` |
| `climate_spring_tuning` | 16 | P1 | 3 | none | `92962b7325672d21cbbf012d4b840365b785464be9d1e04100c97e068df03c42` |
| `climate_spring_tuning` | 17 | P2 | 3 | none | `b03970256b08fa79bbdfa9a1ff5a6a7e2ae9ebddcfe35dee48cbbf60ad34ae55` |
| `climate_spring_tuning` | 18 | P3 | 3 | none | `d5851839c1da15d2ae861a4ce18c2396fa47fdd6b20fd88d9266f3d1a0db2d18` |
| `climate_spring_tuning` | 19 | P4 | 3 | none | `a913d67fffce0602ae634e229aa06cdd497f482dd946921b08ab93e22872818e` |
| `climate_spring_tuning_loops` | 0 | controller-loops | 0 | none | `9dc18a74dd4c2cdbb8970acf3c98f0599d175bfe41364868bb299f8cdc4e92e2` |
| `climate_spring_tuning_loops` | 1 | controller-loops | 1 | none | `f7f27e24ba6b34001d7840f114f2a204334f0b1e16fb149525cc5fa534d95075` |
| `climate_spring_tuning_loops` | 2 | controller-loops | 2 | none | `e99dd96c87b5a9a612f6d8ba8beb5845c34122aaf4bde4625b8bd138212ea043` |
| `climate_spring_tuning_loops` | 3 | controller-loops | 3 | none | `7dcdcadf282c09e3ae2bf2c50729268e5219234899cf67a331873009a1200b22` |
| `climate_spring_tuning_nmpc` | 0 | economic-nmpc | 0 | none | `62659e4347cb0162d457845bfe9f333966d8a35d6d53567b1227a6ca59e97d23` |
| `climate_spring_tuning_nmpc` | 1 | economic-nmpc | 1 | none | `5e3d85e3e4f88e99f7b30fa08dbcd72427683fb1d0493f37e39918a2a77df8d1` |
| `climate_spring_tuning_nmpc` | 2 | economic-nmpc | 2 | none | `03f56a011e0a97f5ce372f253e32f5642ae1a4940225d111a1a60676d469eb2c` |
| `climate_spring_tuning_nmpc` | 3 | economic-nmpc | 3 | none | `918dfb4e5721c2170c4825e1327350aefba445db2043a4e848b4a09307980c5d` |

## Experiments and software

| Experiment | File SHA-256 | Reference | Episodes | Decisions | Their time (s) |
| --- | --- | --- | --- | --- | --- |
| `climate_spring_tuning` | `2e7cf1a6f48957f5a5ae21aa5ca5d54deeff2536c3e7ae99296b8b0d4cdf8dc1` | none | 20 | 137088 | 8.097 |
| `climate_spring_tuning_loops` | `6caf96bed2ce7676360de4b778bbc07e7b7068a7534582052bf2052a56b5186f` | controller-loops | 4 | 672 | 0.009894 |
| `climate_spring_tuning_nmpc` | `ceecaaa585394c70769d59c446487f9ac12f12200a5cc0b4132098e87d0be70a` | economic-nmpc | 4 | 40320 | 1954 |

`climate_spring_tuning` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01.

`climate_spring_tuning_loops` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01.

`climate_spring_tuning_nmpc` ran with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01; scored with greenhouse-sim 0.8.0, protocol 0.8.0, Python 3.14.4, commit c8916c01.

The runner records no wall time for an experiment: the decisions' time is the policies' own, on the runner's timer.
