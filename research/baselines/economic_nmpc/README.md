# The economic controller's house model, fitted on the first benchmark

The published economic controller (P25.9,
`greenhouse_sim/greenhouse_sim/baselines/economic_nmpc.py`) predicts the
benchmark house's air with a model of its own (`HouseModel`): one
well-mixed volume, its temperature and humidity ratio, exchanging heat and
water with the outside through its glass, its leaks and its three roof
vents, heated by its heater and the sun. Its parameters are a file,
`greenhouse_sim/greenhouse_sim/baselines/economic_nmpc.house.v1.json`,
which the controller's settings name and each episode's record digests.
It is written by the two scripts here, and committed as it is written
(decision 0063: needed as it is, and too slow to make on every run).

## What it is fitted on

- **The data** (`collect.py`): each tuning condition of the benchmark
  `climate-spring` version 1, seeds 1 to 4, run for its 7 days as its
  oracle reference runs, the weather to come in its budget, by a policy that
  sets the heater and the roof vents to levels drawn at random, each held
  for 5 to 60 minutes. It keeps every reading of the house's sensors of its
  air, the weather to come, the levels as the run carried them out, and the
  house's true air every minute, which the fit does not use and its error
  report does.
- **The fit** (`fit.py`): what is fixed is the house's description (its
  floor, its glass's law in a wind, its vents' size and swing, the air's
  heat capacity, the heater's rated 30 kW, as the air's heat is otherwise
  known only in proportion to its volume) and the scales the model is
  smoothed at. Its seven other parameters are fitted by least squares on
  hour-long predictions from every quarter hour's reading, against the
  mean of the sensors' readings.
- **Its error:** over 6 hours from every quarter hour's reading, under the
  levels the run gave, root mean square, on each condition with the model
  fitted on all four and on the other three: 0.60 to 0.67 K and 1.45 to
  1.57 % against the sensors' mean, 0.58 to 0.67 K and 1.0 to 1.2 % against
  the house's true air. Most of it is by day: one share of the global
  radiation stands for the sun at every angle, so the model is too cold in
  the morning and too warm at midday. At night it reads some 0.25 K above
  the true air, as the sensors' mean does, the back thermometer reading
  0.5 K high. The file lists every error.

## Running it again

From the repository's root, each condition apart (about 8 minutes each on
a 32-core Linux machine, 75 s a simulated day on an 8-core laptop):

    for seed in 1 2 3 4; do
        uv run python -m research.baselines.economic_nmpc.collect $seed data/
    done
    uv run python -m research.baselines.economic_nmpc.fit data/

The fit takes seconds, and writes the model file.
