import re

import numpy as np

import audit
import guard
import loader
import multimodel
import published
import reproduction
import storage
from settings import SECONDARY

DAY = "20150508"
FOUR = ("oesophagus", "liver", "stomach", "bladder")


def curve(cancers, free):
    cuts = np.concatenate([[np.inf], np.unique(np.concatenate([cancers, free]))[::-1]])
    share = lambda scores: (scores[None, :] >= cuts[:, None]).mean(1).tolist()
    return {"false_positive_rate": share(free), "sensitivity": share(cancers), "at_published_cut": [float((free >= 0).mean()), float((cancers >= 0).mean())],
            "cancers": len(cancers), "cancer_free": len(free)}


def roc(name):
    probes, values, cancer, free = multimodel.cold_data(name)
    scores = multimodel.index(multimodel.MODELS[name], values, probes)
    clean = ~np.isnan(scores)
    return curve(scores[cancer & clean], scores[free & clean])


def one_hospital():
    gsm, probes, values = loader.load("GSE73002")
    fields = storage.metadata("GSE73002")
    group = np.array([storage.group_of(fields[g][0]) for g in gsm])
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", fields[g][2])) else "" for g in gsm])
    x = published.columns(values, probes, published.MIRBIT_NAMES)
    model = multimodel.MODELS["breast 2016"]
    scores = multimodel.index(model, values, probes)
    month = np.char.startswith(day, storage.MONTH)
    pick = {"all": day != "none", "May 2015": month, "8 May 2015": day == DAY}
    routes = {"-20 C": storage.GROUPS["TS_B"], "-80 C": storage.GROUPS["TR_B"]}
    reference = {r.chip for r in reproduction.records_of("GSE211692").values()}
    own = reproduction.records_of("GSE73002")
    seen = np.array([own[g].chip in reference for g in gsm])
    benign = group == storage.GROUPS["TS_G"]
    calls = {period: {route: {"miRBiT": storage.rate(published.mirbit, x, chosen & (group == g)), "Breast 2016": multimodel.rate(scores[chosen & (group == g)]),
                              "also_in_GSE211692": int((seen & chosen & (group == g)).sum())}
                      for route, g in routes.items()} for period, chosen in pick.items()}
    return {**calls, "benign_also_in_GSE211692": int((seen & benign).sum()), "benign": int(benign.sum())}


def bladder_training():
    gsm, probes, values = loader.load("GSE211692")
    records = reproduction.records_of("GSE211692")
    chosen = np.array([records[g].label == "bladder cancer" for g in gsm])
    return audit._rate(published.mirbit(published.columns(values, probes, published.MIRBIT_NAMES)[chosen]).tolist())


if __name__ == "__main__":
    result = {"roc": {n: roc(n) for n in FOUR}, "one_hospital": one_hospital(), "mirbit_bladder_GSE211692": bladder_training()}
    guard.write_json(SECONDARY / "figure-data.json", result)
    print({n: (r["at_published_cut"], r["cancers"], r["cancer_free"]) for n, r in result["roc"].items()}, result["one_hospital"], result["mirbit_bladder_GSE211692"], sep="\n")
