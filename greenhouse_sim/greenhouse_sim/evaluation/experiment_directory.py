"""An experiment's directory, by the names of what is in it: what its runner
writes (`experiment.paired`, which says what each holds) and its evaluator
reads (`evaluation.report`). They are named here, in the evaluation, which
the runner imports to score its episodes, so that both name them alike
without the evaluation importing the runner.
"""

from typing import Final

# The experiment's file as given, and its digest as `sha256sum` writes it.
EXPERIMENT_FILE: Final = "experiment.json"
DIGEST_FILE: Final = "experiment.sha256"
# Each episode's record, `N.json`; the deliveries kept, `N.jsonl`; and its
# scores, `N.json`, N its number in the file's order.
EPISODES: Final = "episodes"
DELIVERIES: Final = "deliveries"
SCORES: Final = "scores"
