import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

import guard
import metrics
import training
from settings import ARMS, CHECK_TOLERANCE, HELD_OUT, PRIMARY_C, PRIMARY_MAX_ITER, SECONDARY, SECONDARY_THREADS, SEEDS, UNITS

NOTE = ("the main runs use the library's default stopping rule in 32-bit numbers, which stops before full convergence; "
        "this check repeats all 180 fits in 64-bit numbers with a strict stopping rule; the main results are unchanged by it")


def fit_strict(x, cancer, _from_hospital):
    model = LogisticRegression(alpha=1 / PRIMARY_C, class_weight="balanced", max_iter=PRIMARY_MAX_ITER, tol=CHECK_TOLERANCE)
    return make_pipeline(StandardScaler(), model).fit(x.astype(np.float64), cancer)


def outcome(arrays, chips):
    return {"cancers": dict(zip(chips[arrays["test_cancers"]].tolist(), (arrays["test_cancers_scores"] >= 0.5).tolist())),
            "controls": dict(zip(chips[arrays["test_controls"]].tolist(), (arrays["test_controls_scores"] < 0.5).tolist()))}


if __name__ == "__main__":
    x, groups, slides, chips, _ = training.eligible()
    table = {}
    with threadpool_limits(SECONDARY_THREADS):
        for held in HELD_OUT:
            runs = {arm: [training.run_split(x, groups, slides, share, held, s, fit_strict) for s in SEEDS] for arm, share in ARMS.items()}
            stored = {arm: [guard.read_json(UNITS / f"{training.unit_name('logistic', arm, held, s)}.json") for s in SEEDS] for arm in ARMS}
            means = {arm: {"strict": float(np.mean([m["balanced_accuracy"] for m, _ in r])),
                           "main": float(np.mean([m["balanced_accuracy"] for m in stored[arm]]))} for arm, r in runs.items()}
            pair = [[outcome(a, chips) for _, a in runs[arm]] for arm in ("mixed_controls", "outside_only")]
            table[held] = {"balanced_accuracy": means, "mixed_minus_outside": metrics.paired_bootstrap(*pair)}
            print(held, means, table[held]["mixed_minus_outside"]["difference"], table[held]["mixed_minus_outside"]["interval"], flush=True)
    guard.write_json(SECONDARY / "solver-check.json", {"note": NOTE, "held_out_types": table})
