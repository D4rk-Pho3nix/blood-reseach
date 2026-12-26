import numpy as np
from scipy.special import logit
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

from settings import BOOTSTRAPS, DECISION_THRESHOLD

NAMES = ("balanced_accuracy", "sensitivity", "specificity", "specificity_outside", "auc", "brier", "calibration_slope")


def _calibration_slope(p, y):
    x = logit(np.clip(p.astype(np.float64), 1e-12, 1 - 1e-12))
    if x[y].min() > x[~y].max():
        return {"calibration_slope": None, "calibration_slope_reason": "cancers and controls are fully separated"}
    if x.std() == 0:
        return {"calibration_slope": None, "calibration_slope_reason": "all scores are equal"}
    scale = x.std()
    fit = LogisticRegression(alpha=0, max_iter=1000, tol=1e-8).fit(x[:, None] / scale, y)
    return {"calibration_slope": float(fit.coef_[0, 0] / scale)}


def evaluate(cancers, controls, outside):
    p, y = np.concatenate([cancers, controls]), np.arange(len(cancers) + len(controls)) < len(cancers)
    sensitivity = float((cancers >= DECISION_THRESHOLD).mean())
    specificity = float((controls < DECISION_THRESHOLD).mean())
    return {"balanced_accuracy": (sensitivity + specificity) / 2, "sensitivity": sensitivity, "specificity": specificity,
            "specificity_outside": float((outside < DECISION_THRESHOLD).mean()), "auc": float(roc_auc_score(y, p)),
            "brier": float(((p - y) ** 2).mean()), **_calibration_slope(p, y)}


def _tally(first, second, part):
    names = sorted({c for run in first for c in run[part]})
    at = {c: i for i, c in enumerate(names)}
    gain, tests = np.zeros(len(names)), np.zeros(len(names))
    for a, b in zip(first, second, strict=True):
        if a[part].keys() != b[part].keys():
            raise ValueError("the two arms were tested on different samples")
        for chip, correct in a[part].items():
            gain[at[chip]] += int(correct) - int(b[part][chip])
            tests[at[chip]] += 1
    return gain, tests


def paired_bootstrap(first, second, replicates=BOOTSTRAPS, seed=0):
    rng = np.random.default_rng(seed)
    observed, drawn, sizes = 0.0, np.zeros(replicates), []
    for part in ("cancers", "controls"):
        gain, tests = _tally(first, second, part)
        weights = rng.multinomial(len(gain), np.full(len(gain), 1 / len(gain)), size=replicates)
        observed += gain.sum() / tests.sum() / 2
        drawn += (weights @ gain) / (weights @ tests) / 2
        sizes.append(len(gain))
    return {"difference": float(observed), "interval": [float(q) for q in np.quantile(drawn, [0.025, 0.975])],
            "replicates": replicates, "distinct_cancers": sizes[0], "distinct_controls": sizes[1]}
