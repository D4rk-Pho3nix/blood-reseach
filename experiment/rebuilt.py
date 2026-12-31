import sys

import joblib
import numpy as np

import further_rules
import guard
import later_rules
import loader
import multimodel
import normalisation
import periods
import published
import reproduction
import rivals
import thirteen_cancers
from settings import PAPER, SECONDARY

BUILT_FROM, UNDETECTED = "GSE137140", "breast cancer"


def index(model, x):
    return 10 * (x @ model["weights"] - model["low"]) / (model["high"] - model["low"]) - model["cut"]


def scores_of(data):
    model = joblib.load(reproduction.MODELS / "p804.joblib")
    return index(model, published.columns(data["values"], data["probes"], model["mirnas"]).astype(np.float64))


def by_type(warm, scores, allowed):
    cancer, breast = later_rules.cancer(warm), warm["label"] == UNDETECTED
    groups = {k: m & allowed for k, m in periods.groups_of(warm).items()}
    return further_rules.by_label(scores, {"all cancers": cancer & allowed, "all but breast cancer": cancer & ~breast & allowed, **groups})


def benign_months(warm, scores):
    benign = rivals.benign_of(warm)
    return {m: {k: multimodel.rate(scores[here]) for k in np.unique(warm["group"][benign]) if (here := benign & (warm["month"] == m) & (warm["group"] == k)).any()} for m in np.unique(warm["month"][benign])}


def release(warm, old):
    place = {c: i for i, c in enumerate(warm["chip"])}
    both = [(i, place[c]) for i, c in enumerate(old["chip"]) if c in place]
    first, second = scores_of(old)[[i for i, _ in both]], scores_of(warm)[[j for _, j in both]]
    known = ~np.isnan(first) & ~np.isnan(second)
    return later_rules.audit._rate(((first >= 0) == (second >= 0))[known].tolist())


def by_route():
    warm, cold, far, old = rivals.warm_data(), rivals.load("GSE59856"), rivals.load("GSE201359"), rivals.load("GSE73002")
    s, first = scores_of(warm), scores_of(old)
    built = further_rules.members(BUILT_FROM)
    names = multimodel.titles("GSE73002")
    mixed = np.array([names[g].startswith(further_rules.MIXED) for g in old["gsm"]])
    return {"GSE211692": by_type(warm, s, np.ones(len(s), bool)), "GSE211692, without GSE137140": by_type(warm, s, np.array([c not in built for c in warm["chip"]])),
            "GSE59856": later_rules.by_label(cold, scores_of(cold)) | {"all cancers": multimodel.rate(scores_of(cold)[later_rules.cancer(cold)])},
            "GSE201359": later_rules.by_label(far, scores_of(far)), "breast": thirteen_cancers.breast(old, first), "prostate disease": multimodel.rate(first[mixed]),
            "breast cancers in the dataset of the model": {r: int(sum(c in built for c in old["chip"][m])) for r, m in thirteen_cancers.breast_groups(old)["all"].items()},
            "months": later_rules.by_month(warm, s, built), "benign by month": benign_months(warm, s), "equal calls under both releases": release(warm, old)}


VALUE_MODELS = {"thirteen cancer types": thirteen_cancers.scores_of, "rebuilt four-microRNA model": scores_of}


def value_distribution(models=VALUE_MODELS):
    common, (gsm, near), (far_gsm, far) = normalisation.shared_values()
    warm, cold = rivals.warm_data(), rivals.load("GSE59856")
    assert list(gsm) == list(warm["gsm"]) and list(far_gsm) == list(cold["gsm"])
    whole, kept = ~np.isnan(far).any(1), warm["group"] != ""
    there, back = normalisation.mapped(near, normalisation.profile(far[whole])), normalisation.mapped(far[whole], normalisation.profile(near[kept]))
    result = {}
    for name, score in models.items():
        first, second = (score({"values": x, "probes": common}) for x in (there, back))
        ill, well = later_rules.cancer(cold)[whole], (cold["label"] == "healthy control")[whole]
        forward = {"cancers": multimodel.rate(first[later_rules.cancer(warm)]), "cancer_hospital": multimodel.rate(first[rivals.benign_of(warm)]), "outside": multimodel.rate(first[warm["group"] == "outside"])}
        reverse = {"cancers": multimodel.rate(second[ill]), "healthy": multimodel.rate(second[well])}
        result[name] = {"forward": forward, "reverse": reverse, "reading": normalisation.reading(forward["cancers"], reverse["cancers"])}
    return result


if __name__ == "__main__":
    loader.require_lock("rebuilt", PAPER)
    parts = {"by-route": by_route, "values": value_distribution}
    for part in sys.argv[1:] or parts:
        guard.write_json(SECONDARY / f"rebuilt-{part}.json", parts[part]())
