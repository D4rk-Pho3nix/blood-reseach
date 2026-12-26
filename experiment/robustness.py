import re

import numpy as np

import guard
import loader
import multimodel
import published
import reproduction
import storage
from settings import BOOTSTRAPS, PAPER, SECONDARY

CONTROLS = ("hsa-miR-149-3p", "hsa-miR-2861", "hsa-miR-4463")
LEVEL, SPECIFICITY, SMALLEST = 10.8, 0.95, 20
FOUR = ("oesophagus", "liver", "stomach", "bladder")
BREAST_GROUPS = {"breast cancer, -80 C (training)": r"TR_B:", "breast cancer, -20 C (test)": r"TS_B:", "benign breast disease, -20 C": r"TS_G:",
                 "prostate disease, -80 C": r"TR_PR:", "healthy, training part": r"TR_N:", "healthy, test part": r"TS_N:"}


def recentred(values, probes):
    x = np.asarray(values, dtype=np.float64)
    return x + (LEVEL - published.columns(x, probes, CONTROLS).mean(1, keepdims=True))


def cut_at(free):
    return np.nextafter(np.quantile(free, SPECIFICITY, method="higher"), np.inf)


def ceiling(cancers, free, seed=0):
    rng = np.random.default_rng(seed)
    found = lambda c, f: float((c >= cut_at(f)).mean())
    drawn = [found(rng.choice(cancers, len(cancers)), rng.choice(free, len(free))) for _ in range(BOOTSTRAPS)]
    return {"sensitivity": found(cancers, free), "interval": [float(q) for q in np.quantile(drawn, [0.025, 0.975])]}


def breast_model():
    model = multimodel.MODELS["breast 2016"]
    gsm, probes, values = loader.load("GSE73002")
    names, scores = multimodel.titles("GSE73002"), multimodel.index(model, values, probes)
    titles = np.array([names[g] for g in gsm])
    own = {group: multimodel.rate(scores[[bool(re.match(p, t)) for t in titles]]) for group, p in BREAST_GROUPS.items()}
    gsm, probes, values = loader.load("GSE59856")
    fields, scores = storage.metadata("GSE59856"), multimodel.index(model, values, probes)
    disease = np.array([fields[g][1].split(": ")[1] for g in gsm])
    other = {"cancers of other types": np.char.find(disease, "cancer") >= 0, "benign": np.char.startswith(disease, "benign"), "healthy": disease == "healthy control"}
    return {"GSE73002": own, "GSE59856, all -80 C": {k: multimodel.rate(scores[m]) for k, m in other.items()}}


def cold(name):
    model = multimodel.MODELS[name]
    probes, values, cancer, free = multimodel.cold_data(name)
    printed, same = (multimodel.index(model, v, probes) for v in (values, recentred(values, probes)))
    clean = ~np.isnan(printed)
    return {"as published": {"cancers": multimodel.rate(printed[cancer]), "cancer_free": multimodel.rate(printed[free])},
            "same normalisation": {"cancers": multimodel.rate(same[cancer]), "cancer_free": multimodel.rate(same[free]),
                                   "auc": multimodel.auc(same[cancer & clean], same[free & clean])},
            "at 95% specificity": ceiling(printed[cancer & clean], printed[free & clean])}


def outside_own_dataset(name):
    model = multimodel.MODELS[name]
    own = {r.chip for r in reproduction.records_of(model.series).values()}
    records = reproduction.records_of("GSE211692")
    gsm, probes, values = loader.load("GSE211692")
    chosen = np.array([records[g].label == model.type_minus20 and records[g].chip not in own for g in gsm])
    count = int(chosen.sum())
    return {"cancers_not_in_own_dataset": count, "rate": multimodel.rate(multimodel.index(model, values, probes)[chosen]) if count >= SMALLEST else None}


if __name__ == "__main__":
    loader.require_lock("robustness", PAPER)
    result = {"breast 2016": breast_model(), "minus80": {n: cold(n) for n in FOUR}, "overlap": {n: outside_own_dataset(n) for n in (*FOUR, "ovary")}}
    guard.write_json(SECONDARY / "robustness.json", result)
    show = lambda r: f"{r['called_cancer']}/{r['total']} [{r['interval'][0]:.3f},{r['interval'][1]:.3f}] blank {r['left_out_blank']}" if r else None
    for place, groups in result["breast 2016"].items():
        for group, r in groups.items():
            print("breast 2016", place, group, show(r))
    for name, r in result["minus80"].items():
        print(name, "| printed", show(r["as published"]["cancers"]), "| recentred", show(r["same normalisation"]["cancers"]), "free", show(r["same normalisation"]["cancer_free"]),
              "auc", r["same normalisation"]["auc"], "| ceiling", r["at 95% specificity"])
    for name, r in result["overlap"].items():
        print(name, r["cancers_not_in_own_dataset"], show(r["rate"]))
