import numpy as np

import cutoff
import guard
from settings import ARMS, HELD_OUT, SECONDARY, SEEDS

NOTE = ("post hoc check, added after the retune verdict: the best balanced accuracy any cut-off could reach on the test samples themselves. "
        "It uses test labels, so it is a ceiling and not a method")


def ceiling(cancers, controls):
    steps = np.unique(np.concatenate([cancers, controls]))
    sensitivity = 1 - np.searchsorted(np.sort(cancers), steps, side="right") / len(cancers)
    specificity = np.searchsorted(np.sort(controls), steps, side="right") / len(controls)
    return float(max(0.5, ((sensitivity + specificity) / 2).max()))


if __name__ == "__main__":
    table = {}
    for held in HELD_OUT:
        for arm in ARMS:
            runs = [cutoff.saved(arm, held, s) for s in SEEDS]
            table.setdefault(held, {})[arm] = float(np.mean([ceiling(r["test_cancers_scores"], r["test_controls_scores"]) for r in runs]))
        print(held, {k: round(v, 3) for k, v in table[held].items()})
    guard.write_json(SECONDARY / "cutoff-ceiling.json", {"note": NOTE, "held_out_types": table})
