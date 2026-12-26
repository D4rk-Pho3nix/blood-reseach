import re
from typing import NamedTuple

import numpy as np
from scipy.stats import rankdata

import audit
import final_test
import guard
import loader
import published
import storage
import training
from settings import BOOTSTRAPS, PAPER, SECONDARY

GATE = 0.05


class Model(NamedTuple):
    weights: dict
    constant: float
    series: str
    cancer: str
    free: str
    published: tuple
    type_minus20: str


MODELS = {
    "oesophagus": Model({"miR-8073": 0.961037, "miR-6794-5p": -0.962054, "miR-3196": 1.31647, "miR-6820-5p": -1.0132, "miR-744-5p": 0.657628,
                         "miR-6799-5p": -0.406723}, -9.799262, "GSE122497", r"Esophageal", r"Non-cancer", (0.96, 0.98), "esophageal squamous cell cancer"),
    "bladder": Model({"miR-6087": -2.21832, "miR-6724-5p": 2.17809, "miR-3960": -1.04605, "miR-1343-5p": -1.57609, "miR-1185-1-3p": 0.202966,
                      "miR-6831-5p": 0.203839, "miR-4695-5p": -0.411172}, 34.7121, "GSE113486", r"Bladder", r"(?!Bladder)", (0.965, 0.89), "bladder cancer"),
    "liver": Model({"miR-320b": 0.200683, "miR-6724-5p": 1.83536, "miR-6877-5p": 0.917188, "miR-4448": -0.180267, "miR-4749-5p": -1.06578,
                    "miR-663a": 0.81661, "miR-4651": -1.2972, "miR-6885-5p": 0.400051}, -17.7924, "GSE113740", r"HCC|Hepatocellular", r"Non-cancer [123]",
                   (0.977, 0.984), "hepatocellular cancer"),
    "stomach": Model({"miR-4257": 2.06054, "miR-6785-5p": -1.25451, "miR-187-5p": 0.834875, "miR-5739": -1.07189}, -4.4385, "GSE164174",
                     r"Gastric", r"Non-cancer", (0.983, 0.977), "gastric cancer"),
    "glioma": Model({"miR-4763-3p": 2.09406, "miR-1915-3p": 1.35369, "miR-3679-5p": -0.378659}, -32.11268, "GSE139031", r"Glioma", r"Non-cancer|Benign",
                    (0.95, 0.97), ""),
    "ovary": Model({"miR-320a": 0.581, "miR-665": 0.691, "miR-3184-5p": -0.704, "miR-6717-5p": -0.313, "miR-4459": -1.302, "miR-6076": 0.729,
                    "miR-3195": 0.676, "miR-1275": 0.716, "miR-3185": 0.672, "miR-4640-5p": -0.384}, -9.375, "GSE106817", r"Ovarian Cancer", r"non-Cancer",
                   (0.99, 1.0), "ovarian cancer"),
    "breast 2016": Model({"miR-1246": 0.25, "miR-1307-3p": 0.49, "miR-4634": -1.06, "miR-6875-5p": 1.89, "miR-6861-5p": 0.31}, -13.94, "GSE73002",
                         r"TS_B", r"TS_N|TS_G", (0.973, 0.829), "breast cancer"),
}
MINUS80 = {"oesophagus": "esophagus cancer", "stomach": "stomach cancer", "liver": "liver cancer"}


def locked_formulas():
    text = (PAPER / "multi-model-plan.md").read_text()
    names = {"ovary": "ovary, model 1"}
    formulas = {}
    for name in MODELS:
        cell = re.search(rf"^\| {names.get(name, name)} \| ([^|]*miR[^|]*) \|", text, re.M)[1]
        signed = [(sign, number, probe) for sign, number, probe in re.findall(r"(- |\+ |^-?)?(\d+\.\d+)(?: (miR-\S+))?", cell)]
        value = lambda sign, number: -float(number) if "-" in sign else float(number)
        formulas[name] = ({p: value(s, n) for s, n, p in signed if p}, next(value(s, n) for s, n, p in signed if not p))
    return formulas


def index(model, values, probes):
    x = published.columns(values, probes, [f"hsa-{m}" for m in model.weights]).astype(np.float64)
    return x @ np.array(list(model.weights.values())) + model.constant


def rate(scores):
    complete = scores[~np.isnan(scores)]
    return {**audit._rate((complete >= 0).tolist()), "left_out_blank": int(np.isnan(scores).sum())}


def marks(found, false_calls):
    low, high = audit.exact_interval(*found)
    false_low, false_high = audit.exact_interval(*false_calls)
    result = [name for name, applies in (("holds", low > 0.5 and false_high < 0.5), ("misses cancers at -80 C", high < 0.5),
                                         ("calls everyone cancer", false_low > 0.5)) if applies]
    return result or ["inconclusive"]


def _auc(cancers, free):
    ranks = rankdata(np.concatenate([cancers, free]))[:len(cancers)]
    return (ranks.sum() - len(cancers) * (len(cancers) + 1) / 2) / (len(cancers) * len(free))


def auc(cancers, free, seed=0):
    rng = np.random.default_rng(seed)
    drawn = [_auc(rng.choice(cancers, len(cancers)), rng.choice(free, len(free))) for _ in range(BOOTSTRAPS)]
    return {"auc": float(_auc(cancers, free)), "interval": [float(q) for q in np.quantile(drawn, [0.025, 0.975])]}


def titles(series):
    rows = guard.read_json(next((storage.VERIFICATION / "data").glob(f"*/{series}.json")))
    field = lambda key: next(v for k, v in rows if k == key)
    return dict(zip(field("!Sample_geo_accession"), field("!Sample_title")))


def reproduce(model):
    gsm, probes, values = loader.load(model.series)
    if model.series in ("GSE122497", "GSE113486", "GSE113740", "GSE139031", "GSE106817", "GSE73002"):
        names = np.array([titles(model.series)[g] for g in gsm])
    else:
        labels = storage.reproduction.records_of(model.series)
        names = np.array([labels[g].label for g in gsm])
    scores = index(model, values, probes)
    cancer, free = (np.array([bool(re.match(p, n)) for n in names]) for p in (model.cancer, model.free))
    own = (rate(scores[cancer])["share"], 1 - rate(scores[free])["share"])
    passed = all(round(abs(a - b), 9) <= GATE for a, b in zip(own, model.published))
    return {"published": model.published, "own": own, "cancers": int(cancer.sum()), "free": int(free.sum()), "status": "passed" if passed else "failed"}


def cold_data(name):
    if name == "bladder":
        gsm, probes, values = loader.load(final_test.SERIES)
        group = {s.gsm: s.group for s in final_test.samples()}
        place = np.array([group[g] for g in gsm])
        return probes, values, np.char.endswith(place, "cancers"), place == "yokohama_controls"
    gsm, probes, values = loader.load("GSE59856")
    fields = storage.metadata("GSE59856")
    disease = np.array([fields[g][1].split(": ")[1] for g in gsm])
    return probes, values, disease == MINUS80[name], disease == "healthy control"


def minus80(name, model):
    probes, values, cancer, free = cold_data(name)
    scores = index(model, values, probes)
    found, false_calls = rate(scores[cancer]), rate(scores[free])
    count = lambda r: (r["called_cancer"], r["total"])
    clean = ~np.isnan(scores)
    return {"cancers": found, "cancer_free": false_calls, "marks": marks(count(found), count(false_calls)), "auc": auc(scores[cancer & clean], scores[free & clean])}


def training_domain():
    gsm, probes, values = loader.load("GSE211692")
    labels = storage.reproduction.records_of("GSE211692")
    kinds = np.array([labels[g].label for g in gsm])
    x, groups, _, _, own_probes = training.eligible()

    def scored(model):
        s = index(model, x, own_probes)
        benign = ~np.isin(groups, ["cancer", "outside"])
        return {"benign_minus20": rate(s[benign]), "outside_minus80": rate(s[groups == "outside"]),
                "own_cancer_minus20": rate(index(model, values, probes)[kinds == model.type_minus20]) if model.type_minus20 else None}
    return scored


if __name__ == "__main__":
    loader.require_lock("multi-model", PAPER)
    if locked_formulas() != {n: (m.weights, m.constant) for n, m in MODELS.items()}:
        raise ValueError("formulas differ from the locked plan")
    domain, result = training_domain(), {}
    for name, model in MODELS.items():
        gate = reproduce(model)
        result[name] = {"reproduction": gate}
        if gate["status"] == "passed":
            result[name] |= {"gse211692": domain(model)} | ({"minus80": minus80(name, model)} if name in (*MINUS80, "bladder") else {})
        print(name, gate["status"], [round(v, 3) for v in gate["own"]], gate["published"], flush=True)
    guard.write_json(SECONDARY / "multi-model.json", result)
