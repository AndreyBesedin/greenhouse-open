"""Example 03's rule as an experiment makes a policy: from its settings.

Not an example of its own, but the policy example 06 runs, by its factory
`naive_heating:NaiveHeating`. An experiment's runner imports a factory by
its module's name, so the module is one Python can import, from this
folder: `python examples/06_run_an_experiment.py` finds it beside itself,
and `python -m greenhouse_sim.experiment` from this folder, or with it on
`PYTHONPATH`.

The rule is example 03's, the heater on below one temperature and off
above another, but the two are its settings, its band, rather than fixed:
`{"on_below_c": 15.0, "off_above_c": 17.0}` is example 03's, and gives the
run example 03 gives it. The rule draws nothing, so it takes no seed. It
is the simulator's baseline of the same name (P25.5), which this module
gives under its own name: an experiment may name it there too, as
`greenhouse_sim.baselines.naive_heating:NaiveHeating`, from any folder.
"""

from greenhouse_sim.baselines.naive_heating import NaiveHeating as NaiveHeating
