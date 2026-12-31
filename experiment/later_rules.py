import re

import numpy as np

import audit
import further_rules
import guard
import linking
import loader
import multimodel
import periods
import published
import rivals
import robustness
from settings import PAPER, SECONDARY

LOWER, HIGHER = -1, 1
SINGLES = {"miR-1273g-3p": (LOWER, 7.48, (0.87, 0.92)), "miR-1343-5p": (HIGHER, 10.21, (0.81, 0.88)), "miR-6778-5p": (LOWER, 7.93, (0.84, 0.84)), "miR-619-5p": (LOWER, 6.89, (0.86, 0.84)),
           "miR-4732-5p": (LOWER, 5.63, (0.78, 0.88)), "miR-6087": (HIGHER, 11.65, (0.60, 1.00)), "miR-8071": (HIGHER, 6.75, (0.59, 0.96)), "miR-6768-5p": (HIGHER, 8.93, (0.76, 0.92)),
           "miR-4433a-3p": (LOWER, 7.23, (0.56, 0.96)), "miR-7641": (LOWER, 7.05, (0.59, 0.92)), "miR-4454": (LOWER, 9.53, (0.68, 0.84)), "miR-1260a": (LOWER, 6.26, (0.70, 0.84))}
VALIDATION = {"miR-1273g-3p": (0.81, 0.96), "miR-1343-5p": (0.83, 0.68), "miR-6087": (0.59, 0.84)}
WEIGHTS = {("miR-6781-5p", "miR-6789-5p"): 3.903316, ("miR-6893-5p", "miR-1290"): 3.613282, ("miR-6784-5p", "miR-5100"): 3.138672, ("miR-125a-3p", "miR-221-3p"): 2.603476}
OFFSET, OESOPHAGUS = -8.312100, "four pairs, oesophagus"
RECALL = {"GSE106817": 0.9659, "GSE112264": 0.9200}
BUILT_ON = further_rules.BUILT_ON | {OESOPHAGUS: "GSE122497"}


def single(data, name):
    direction, cut, _ = SINGLES[name]
    return direction * (published.columns(data["values"], data["probes"], [f"hsa-{name}"])[:, 0] - cut)


def on_array(data, name):
    return loader.probe_ids_by_name()[f"hsa-{name}"] in data["probes"]


def singles(data):
    return {n: single(data, n) for n in SINGLES}


def weighted(inputs, reverse=True):
    first_larger = inputs[:, 0::2] > inputs[:, 1::2]
    chosen = ~first_larger if reverse else first_larger
    return np.where(np.isnan(inputs).any(1), np.nan, chosen @ np.array(list(WEIGHTS.values())) + OFFSET)


def four_pairs(data, reverse=True):
    return weighted(published.columns(data["values"], data["probes"], [f"hsa-{m}" for pair in WEIGHTS for m in pair]), reverse)


def entry(name, cancers, free):
    own = (cancers["share"], 1 - free["share"])
    training = SINGLES[name][2]
    used = VALIDATION.get(name, training)
    return {"compared_with": "validation" if name in VALIDATION else "training", "printed": used, "printed_training": training, "own": own,
            "status": gate(used, own), "status_training": gate(training, own)}


def gate(printed, own):
    return "passed" if all(round(abs(p - o), 9) <= multimodel.GATE for p, o in zip(printed, own, strict=True)) else "failed"


def cancer(data):
    return np.array([linking.status(k) == "cancer" for k in data["label"]])


def in_warm(warm, scores, kind):
    own, benign, outside = warm["label"] == kind, rivals.benign_of(warm), warm["group"] == "outside"
    return {"own type": multimodel.rate(scores[own]), "all cancers": multimodel.rate(scores[cancer(warm)]), "benign": multimodel.rate(scores[benign]), "outside": multimodel.rate(scores[outside]),
            "auc, benign": multimodel.auc(rivals.known(scores[own]), rivals.known(scores[benign])), "auc, outside": multimodel.auc(rivals.known(scores[own]), rivals.known(scores[outside]))}


def by_label(data, scores):
    return further_rules.by_label(scores, {k: data["label"] == k for k in np.unique(data["label"])})


def breast_routes(old, scores):
    names = multimodel.titles("GSE73002")
    title = np.array([names[g] for g in old["gsm"]])
    return {r: multimodel.rate(scores[np.char.startswith(title, p)]) for r, p in (("-20 C", "TS_B"), ("-80 C", "TR_B"))}


def reverse_rules(warm, cold, old):
    data = rivals.load("GSE201359")
    own = data["label"] == "UC"
    result = {}
    for name, s in singles(data).items():
        found, wrong = multimodel.rate(s[own]), multimodel.rate(s[~own])
        result[name] = {"cancers": found, "cancer_free": wrong, "auc": multimodel.auc(rivals.known(s[own]), rivals.known(s[~own])), "entry": entry(name, found, wrong),
                        "GSE211692": in_warm(warm, single(warm, name), "bladder cancer"), "GSE59856": by_label(cold, single(cold, name)), "GSE73002": breast_routes(old, single(old, name)) if on_array(old, name) else None}
    return result


def recall(series):
    data = rivals.load(series)
    own = np.array([bool(re.match("esophageal", k, re.I)) for k in data["label"]])
    found = {d: multimodel.rate(four_pairs(data, r)[own]) for d, r in (("reversed", True), ("as printed", False))}
    return found | {"printed": RECALL.get(series), "status": gate((RECALL[series],), (found["reversed"]["share"],)) if series in RECALL else "built on it"}


def release(warm, old):
    place = {c: i for i, c in enumerate(warm["chip"])}
    both = [(i, place[c]) for i, c in enumerate(old["chip"]) if c in place]
    first, second = four_pairs(old)[[i for i, _ in both]], four_pairs(warm)[[j for _, j in both]]
    known = ~np.isnan(first) & ~np.isnan(second)
    return audit._rate(((first >= 0) == (second >= 0))[known].tolist())


def oesophagus(warm, cold, old):
    s, own = four_pairs(cold), cold["label"] == "esophagus cancer"
    against = {k: multimodel.auc(rivals.known(s[own]), rivals.known(s[m])) for k, m in {k: cold["label"] == k for k in np.unique(cold["label"]) if linking.status(k) != "cancer"}.items()}
    return {"recall": {g: recall(g) for g in ("GSE122497", *RECALL)}, "GSE211692": in_warm(warm, four_pairs(warm), "esophageal squamous cell cancer"), "GSE211692 by group": further_rules.by_label(four_pairs(warm), periods.groups_of(warm)),
            "GSE59856": by_label(cold, s), "GSE59856, auc": against, "GSE59856, at 95% specificity": robustness.ceiling(rivals.known(s[own]), rivals.known(s[cold["label"] == "healthy control"])), "GSE73002": breast_routes(old, four_pairs(old)), "equal calls under both releases": release(warm, old)}


def by_month(warm, scores, built):
    new = np.array([c not in built for c in warm["chip"]])
    rates = {g: periods.monthly(scores, m & new, warm["month"]) for g, m in periods.groups_of(warm).items()}
    return {g: {"range": periods.extremes(r), "by_month": r} for g, r in rates.items() if len(r) >= 2}


def months(warm):
    scores = {n: s for n, s in further_rules.scores_of(warm).items() if n != further_rules.STRICT} | {OESOPHAGUS: four_pairs(warm)}
    return {n: by_month(warm, s, further_rules.members(BUILT_ON[n])) for n, s in scores.items()}


def main():
    loader.require_lock("later_rules", PAPER)
    warm, cold, old = rivals.warm_data(), rivals.load("GSE59856"), rivals.load("GSE73002")
    guard.write_json(SECONDARY / "later-rules.json", {"twelve rules": reverse_rules(warm, cold, old), OESOPHAGUS: oesophagus(warm, cold, old), "months": months(warm)})


if __name__ == "__main__":
    main()
