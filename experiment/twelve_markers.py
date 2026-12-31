import numpy as np
from sklearn.linear_model import LogisticRegressionCV
from sklearn.model_selection import StratifiedKFold
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

import further_rules
import guard
import later_rules
import linking
import loader
import multimodel
import published
import rivals
import thirteen_cancers
from settings import PAPER, SECONDARY

MARKERS = ("miR-1228-5p", "miR-1268a", "miR-1233-5p", "miR-1343-3p", "miR-663a", "miR-3648", "miR-4258", "miR-4286", "miR-6787-5p", "miR-6802-5p", "miR-5001-5p", "miR-5100")
THRESHOLD, LIMIT, BUILT_FROM = 0.677, 0.03, "GSE137140"
PRINTED = {"GSE122497": (1.000, 0.914), "GSE73002": (0.895, 0.983)}


def inputs(data):
    return published.columns(data["values"], data["probes"], [f"hsa-{m}" for m in MARKERS]).astype(np.float64)


def fit(x, y):
    folds = StratifiedKFold(10, shuffle=True, random_state=0)
    model = LogisticRegressionCV(Cs=np.logspace(-4, 4, 20), cv=folds, scoring="neg_log_loss", max_iter=5000)
    return make_pipeline(StandardScaler(), model).fit(x, y)


def scores(model, x):
    known = ~np.isnan(x).any(1)
    result = np.full(len(x), np.nan)
    result[known] = model.predict_proba(x[known])[:, 1] - THRESHOLD
    return result


def is_free(label):
    return label.lower().startswith("non-cancer")


def training_rows(data):
    x, lower = inputs(data), np.char.lower(data["label"].astype(str))
    ill = np.array([linking.status(k) == "cancer" for k in data["label"]]) & (np.char.find(lower, "post") < 0)
    well = np.array([linking.status(k) == "cancer-free" for k in data["label"]])
    rows = (ill | well) & ~np.isnan(x).any(1)
    return x[rows], ill[rows]


def entry(data, s, printed):
    found = multimodel.rate(s[later_rules.cancer(data)])
    wrong = multimodel.rate(s[np.array([is_free(k) for k in data["label"]])])
    own = (found["share"], 1 - wrong["share"])
    return {"cancers": found, "cancer_free": wrong, "printed": printed, "own": own, "passed": all(round(abs(p - o), 9) <= LIMIT for p, o in zip(printed, own, strict=True))}


def by_group(data, s):
    return later_rules.by_label(data, s) | {"all cancers": multimodel.rate(s[later_rules.cancer(data)])}


def warm_groups(warm, s, allowed):
    masks = {"all cancers": later_rules.cancer(warm), "benign patients": rivals.benign_of(warm), "outside controls": warm["group"] == "outside"}
    return further_rules.by_label(s, {k: m & allowed for k, m in masks.items()})


def main():
    loader.require_lock("twelve_markers", PAPER)
    x, y = training_rows(rivals.load(BUILT_FROM))
    model = fit(x, y)
    of = lambda data: scores(model, inputs(data))
    first, old = rivals.load("GSE122497"), rivals.load("GSE73002")
    result = {"training": {"cancers": int(y.sum()), "cancer_free": int((~y).sum())}, "weights": dict(zip(MARKERS, model[-1].coef_[0].tolist())),
              "entry": {"GSE122497": entry(first, of(first), PRINTED["GSE122497"]), "GSE73002": entry(old, of(old), PRINTED["GSE73002"])}}
    result["status"] = "passed" if all(e["passed"] for e in result["entry"].values()) else "failed"
    warm, built = rivals.warm_data(), further_rules.members(BUILT_FROM)
    s = of(warm)
    result |= {"GSE73002 by route": thirteen_cancers.breast(old, of(old)),
               "GSE211692": warm_groups(warm, s, np.ones(len(s), bool)), "GSE211692, without GSE137140": warm_groups(warm, s, np.array([c not in built for c in warm["chip"]]))}
    cold, far = rivals.load("GSE59856"), rivals.load("GSE201359")
    result |= {"GSE59856": by_group(cold, of(cold)), "GSE201359": later_rules.by_label(far, of(far))}
    guard.write_json(SECONDARY / "twelve-markers.json", result)


if __name__ == "__main__":
    main()
