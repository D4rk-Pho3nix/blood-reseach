import re

import numpy as np

import audit
import further_rules
import guard
import later_rules
import linking
import loader
import multimodel
import periods
import published
import rivals
from settings import PAPER, SECONDARY

WEIGHTS = {"miR-663a": 0.0005032411, "miR-6802-5p": 0.0006917428, "miR-8073": 0.0072807475, "miR-3184-5p": -0.0194274974}
CONSTANT, PRINTED = -1.1271024323, (0.9773, 0.9413)
SERIES, FREE_FROM = ("GSE106817", "GSE112264", "GSE113486", "GSE113740"), ("GSE106817", "GSE112264", "GSE113486")


def score(values):
    return np.exp2(values) @ np.array(list(WEIGHTS.values())) + CONSTANT


def scores_of(data):
    return score(published.columns(data["values"], data["probes"], [f"hsa-{m}" for m in WEIGHTS]).astype(np.float64))


def entry():
    cancers, free = {}, {}
    for series in SERIES:
        data = rivals.load(series)
        for chip, label, s in zip(data["chip"], data["label"], scores_of(data)):
            if linking.status(label) == "cancer":
                cancers.setdefault(chip, s)
            elif series in FREE_FROM and re.match("non-cancer", label, re.I):
                free.setdefault(chip, s)
    found, wrong = (np.array(list(g.values())) for g in (cancers, free))
    sick, well = multimodel.rate(found), multimodel.rate(wrong)
    own = (sick["share"], 1 - well["share"])
    return {"cancers": sick, "cancer_free": well, "auc": multimodel.auc(rivals.known(found), rivals.known(wrong)), "printed": PRINTED, "own": own, "status": later_rules.gate(PRINTED, own)}


def breast_groups(old):
    names = multimodel.titles("GSE73002")
    title = np.array([names[g] for g in old["gsm"]])
    rows = guard.read_json(periods.crossroute.metadata_file("GSE73002"))
    files = dict(zip(next(v for k, v in rows if k == "!Sample_geo_accession"), next(v for k, v in rows if k == "!Sample_supplementary_file")))
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", files[g])) else "" for g in old["gsm"]])
    return {p: {r: np.char.startswith(title, t) & np.char.startswith(day, start) for r, t in (("-20 C", "TS_B"), ("-80 C", "TR_B"))} for p, start in further_rules.PERIODS.items()}


def breast(old, scores):
    return {p: {r: multimodel.rate(scores[m]) for r, m in routes.items()} for p, routes in breast_groups(old).items()}


def cold(data):
    s = scores_of(data)
    own = later_rules.cancer(data)
    return {"all cancers": multimodel.rate(s[own]), "by label": later_rules.by_label(data, s),
            "auc": {k: multimodel.auc(rivals.known(s[own]), rivals.known(s[data["label"] == k])) for k in np.unique(data["label"]) if linking.status(k) != "cancer"}}


def equal_calls(warm, old):
    place = {c: i for i, c in enumerate(warm["chip"])}
    both = [(i, place[c]) for i, c in enumerate(old["chip"]) if c in place]
    first, second = scores_of(old)[[i for i, _ in both]], scores_of(warm)[[j for _, j in both]]
    usable = ~np.isnan(first) & ~np.isnan(second)
    return audit._rate(((first >= 0) == (second >= 0))[usable].tolist())


def main():
    loader.require_lock("thirteen_cancers", PAPER)
    warm, old, far = rivals.warm_data(), rivals.load("GSE73002"), rivals.load("GSE201359")
    guard.write_json(SECONDARY / "thirteen-cancers.json", {
        "entry": entry(), "GSE59856": cold(rivals.load("GSE59856")), "GSE201359": later_rules.by_label(far, scores_of(far)), "GSE73002": breast(old, scores_of(old)),
        "GSE211692": later_rules.by_label({"label": np.where(later_rules.cancer(warm), "all cancers", "other")}, scores_of(warm)) | further_rules.by_label(scores_of(warm), periods.groups_of(warm)),
        "equal calls under both releases": equal_calls(warm, old)})


if __name__ == "__main__":
    main()
