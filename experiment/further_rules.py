import re
from functools import cache

import numpy as np

import audit
import crossroute
import guard
import linking
import loader
import multimodel
import periods
import published
import rivals
from settings import PAPER, SECONDARY

PROSTATE = multimodel.Model({"miR-17-3p": 0.657037, "miR-1185-2-3p": 0.384996}, -6.34099, "GSE112264", "", "", (0.90, 0.90), "prostate cancer")
PAIRS = {
    "five pairs, glioma": (("miR-125a-3p", "miR-1914-5p"), ("miR-125a-3p", "miR-3162-3p"), ("miR-887-3p", "miR-1225-3p"), ("miR-1203", "miR-1470"), ("miR-1203", "miR-7108-3p")),
    "thirteen pairs, ovary": (("miR-6893-5p", "miR-1290"), ("miR-6800-5p", "miR-1275"), ("miR-6800-5p", "miR-1290"), ("miR-7845-5p", "miR-4787-3p"), ("miR-6763-5p", "miR-1238-5p"),
                              ("miR-6784-5p", "miR-5100"), ("miR-3620-5p", "miR-1275"), ("miR-7845-5p", "miR-320a"), ("miR-6800-5p", "miR-296-5p"), ("miR-760", "miR-665"),
                              ("miR-6089", "miR-4532"), ("miR-6786-5p", "miR-3663-3p"), ("miR-6794-5p", "miR-1290")),
}
STRICT = "five pairs, glioma, strict reading"
MARKER, MARKER_CUT = "miR-1343-3p", 8.2
REPRODUCED = {
    "prostate": ("GSE112264", r"Prostate Cancer", r"Negative prostate biopsy", (0.90, 0.90)),
    "five pairs, glioma": ("GSE139031", r"Glioma", r"Non-cancer", (1.0, 1.0)),
    "thirteen pairs, ovary": ("GSE113486", r"Ovarian Cancer", r"Non-cancer", (0.975, 1.0)),
    "one microRNA, stomach": ("GSE113486", r"Gastric Cancer", r"Non-cancer", (1.0, 1.0)),
}
BUILT_ON = {"prostate": "GSE112264", "five pairs, glioma": "GSE113486", STRICT: "GSE113486", "thirteen pairs, ovary": "GSE106817", "one microRNA, stomach": "GSE106817"}
OWN = {"prostate": "prostate cancer", "five pairs, glioma": "intraparenchymal brain tumors", STRICT: "intraparenchymal brain tumors", "thirteen pairs, ovary": "ovarian cancer", "one microRNA, stomach": "gastric cancer"}
MIXED, MIXED_CANCERS = "TR_PR", 51
PERIODS = {"all": "", "September 2014": "201409", "May 2015": "201505", "8 May 2015": "20150508"}


def majority(kept):
    return 2 * kept.sum(1) < kept.shape[1]


def at_most_three_kept(kept):
    return kept.sum(1) <= 3


def vote(inputs, rule):
    kept = inputs[:, 0::2] > inputs[:, 1::2]
    return np.where(np.isnan(inputs).any(1), np.nan, np.where(rule(kept), 1.0, -1.0))


def pair_scores(data, name, rule=majority):
    return vote(published.columns(data["values"], data["probes"], [f"hsa-{m}" for pair in PAIRS[name] for m in pair]), rule)


def scores_of(data):
    marker = published.columns(data["values"], data["probes"], [f"hsa-{MARKER}"])[:, 0]
    return {"prostate": multimodel.index(PROSTATE, data["values"], data["probes"]), "five pairs, glioma": pair_scores(data, "five pairs, glioma"),
            STRICT: pair_scores(data, "five pairs, glioma", at_most_three_kept), "thirteen pairs, ovary": pair_scores(data, "thirteen pairs, ovary"),
            "one microRNA, stomach": np.where(np.isnan(marker), np.nan, np.where(marker > MARKER_CUT, 1.0, -1.0))}


def bounds(called, total, cancers):
    return [max(0, called - (total - cancers)), min(cancers, called)]


@cache
def members(series):
    return {r.chip for r in linking.read_records(crossroute.metadata_file(series))}


def reproduced(name):
    series, cancer, free, printed = REPRODUCED[name]
    data = rivals.load(series)
    s, label = scores_of(data)[name], data["label"]
    found, wrong = (multimodel.rate(s[np.array([bool(re.match(p, k)) for k in label])]) for p in (cancer, free))
    own = (found["share"], 1 - wrong["share"])
    return {"series": series, "printed": printed, "own": own, "cancers": found, "cancer_free": wrong, "status": published.gate(printed, own)}


def by_label(scores, groups):
    return {k: multimodel.rate(scores[m]) for k, m in groups.items() if (m & ~np.isnan(scores)).any()}


def warm_calls(warm, scores):
    groups = periods.groups_of(warm) | {f"benign, {t}": warm["group"] == t for t in np.unique(warm["group"][rivals.benign_of(warm)])}
    cancer = np.array([linking.status(k) == "cancer" for k in warm["label"]])
    result = {}
    for name, s in scores.items():
        new = np.array([c not in members(BUILT_ON[name]) for c in warm["chip"]])
        own = warm["label"] == OWN[name]
        result[name] = {**by_label(s, groups), "all cancers": multimodel.rate(s[cancer]), "own cancers, not in the dataset of the rule": multimodel.rate(s[own & new])}
    return result


def cold_calls(series):
    data = rivals.load(series)
    groups = {k: data["label"] == k for k in np.unique(data["label"])}
    return {name: by_label(s, groups) for name, s in scores_of(data).items()}


def one_hospital(warm):
    old, titles = rivals.load("GSE73002"), multimodel.titles("GSE73002")
    title = np.array([titles[g] for g in old["gsm"]])
    rows = guard.read_json(crossroute.metadata_file("GSE73002"))
    files = dict(zip(next(v for k, v in rows if k == "!Sample_geo_accession"), next(v for k, v in rows if k == "!Sample_supplementary_file")))
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", files[g])) else "" for g in old["gsm"]])
    routes = {"-20 C": np.char.startswith(title, "TS_B"), "-80 C": np.char.startswith(title, "TR_B")}
    benign, mixed = np.char.startswith(title, "TS_G"), np.char.startswith(title, MIXED)
    scores = scores_of(old)
    breast = {n: {p: {r: multimodel.rate(s[m & np.char.startswith(day, start)]) for r, m in routes.items()} for p, start in PERIODS.items()} | {"benign breast disease, -20 C": multimodel.rate(s[benign])} for n, s in scores.items()}
    prostate = {n: multimodel.rate(s[mixed]) for n, s in {**scores, **periods.scores_of(old)}.items()}
    index = scores["prostate"][mixed]
    built = {n: {r: sum(c in members(BUILT_ON[n]) for c in old["chip"][m]) for r, m in routes.items()} for n in scores}
    return {"breast": breast, "breast cancers in the dataset of the rule": built,
            "prostate disease": {n: r | {"cancers_found": bounds(r["called_cancer"], r["total"], MIXED_CANCERS)} for n, r in prostate.items()},
            "prostate disease, days": sorted(set(day[mixed])), "prostate index, highest": float(np.nanmax(index)),
            "0 of 51": audit._rate([False] * MIXED_CANCERS)}


def release(warm):
    old = rivals.load("GSE73002")
    place = {c: i for i, c in enumerate(warm["chip"])}
    both = [(i, place[c]) for i, c in enumerate(old["chip"]) if c in place]
    first, second = scores_of({**old, "values": old["values"][[i for i, _ in both]]}), scores_of({**warm, "values": warm["values"][[j for _, j in both]]})
    known = {n: ~np.isnan(first[n]) & ~np.isnan(second[n]) for n in first}
    return {n: audit._rate(((first[n] >= 0) == (second[n] >= 0))[known[n]].tolist()) for n in first}


def main():
    loader.require_lock("further_rules", PAPER)
    warm = rivals.warm_data()
    scores = scores_of(warm)
    guard.write_json(SECONDARY / "further-rules.json", {
        "reproduction": {n: reproduced(n) for n in REPRODUCED}, "GSE211692": warm_calls(warm, scores),
        "months of the prostate cancers": sorted(set(warm["month"][warm["label"] == "prostate cancer"])),
        "GSE59856": cold_calls("GSE59856"), "GSE201359": cold_calls("GSE201359"), "GSE73002": one_hospital(warm), "equal calls under both releases": release(warm)})


if __name__ == "__main__":
    main()
