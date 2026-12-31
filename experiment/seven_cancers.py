import numpy as np

import further_rules
import guard
import later_rules
import linking
import loader
import multimodel
import periods
import published
import rebuilt
import reproduction
import rivals
import thirteen_cancers
from settings import PAPER, SECONDARY, SURGERY

MIRNAS, CUT, SEEDS = ("hsa-miR-5100", "hsa-miR-1228-5p", "hsa-miR-8073", "hsa-miR-663a"), 5.3, 200
SETS = (("GSE137140",), ("GSE106817", "GSE113740", "GSE113486"), ("GSE122497", "GSE164174", "GSE112264", "GSE139031"))
CONTROLS = (677, 131, 600)
CANCERS = ({"lung": 208}, {"ovary": 200, "liver": 200, "bladder": 200}, {"oesophagus": 200, "stomach": 200, "prostate": 200})
KINDS = {"lung cancer, pre-operation": "lung", "ovarian cancer": "ovary", "hcc": "liver", "hepatocellular carcinoma": "liver", "bladder cancer": "bladder", "esophageal cancer": "oesophagus",
         "gastric cancer": "stomach", "prostate cancer": "prostate", "biliary tract cancer": "biliary", "breast cancer": "breast", "colorectal cancer": "colorectal", "glioma": "glioma",
         "pancreatic cancer": "pancreas", "sarcoma": "sarcoma"}
PRINTED = ({"lung": 0.99}, {"biliary": 1.00, "bladder": 0.99, "colorectal": 0.92, "oesophagus": 0.91, "stomach": 1.00, "glioma": 0.98, "liver": 0.84, "ovary": 0.79, "pancreas": 0.91, "prostate": 0.98, "sarcoma": 0.75},
           {"stomach": 1.00, "glioma": 0.96, "oesophagus": 0.92, "prostate": 0.95})
SPECIFICITY = (1.00, 0.99, 0.98)


def samples():
    seen, rows = set(), []
    for number, group in enumerate(SETS):
        for series in group:
            data = rivals.load(series)
            x = published.columns(data["values"], data["probes"], MIRNAS).astype(np.float64)
            for chip, label, values in zip(data["chip"], data["label"], x):
                if label != SURGERY and chip not in seen:
                    seen.add(chip)
                    kind = "free" if linking.status(label) == "cancer-free" else KINDS.get(label.lower(), "")
                    rows.append((chip, number, kind, values))
    chips, sets, kinds, values = zip(*rows)
    return {"chip": np.array(chips), "set": np.array(sets), "kind": np.array(kinds), "values": np.array(values)}


def drawn(s, seed):
    rng, whole = np.random.default_rng(seed), ~np.isnan(s["values"]).any(1)
    pools = [(number, kind, n) for number, wanted in enumerate(CANCERS) for kind, n in {**wanted, "free": CONTROLS[number]}.items()]
    return np.concatenate([rng.choice(np.flatnonzero(whole & (s["set"] == number) & (s["kind"] == kind)), n, replace=False) for number, kind, n in pools])


def fit(s, draw):
    x, cancer = s["values"][draw], s["kind"][draw] != "free"
    weights = reproduction.t_statistics(x, cancer)
    total = x @ weights
    return {"mirnas": MIRNAS, "weights": weights, "low": total.min(), "high": total.max(), "cut": CUT}


def weighted(rates, sizes):
    return sum(r * n for r, n in zip(rates, sizes, strict=True)) / sum(sizes)


def entry(s, draw, model):
    rest = np.ones(len(s["set"]), bool)
    rest[draw] = False
    scores = rebuilt.index(model, s["values"])
    types = {(n, k): multimodel.rate(scores[rest & (s["set"] == n) & (s["kind"] == k)]) for n, wanted in enumerate(PRINTED) for k in wanted}
    free = {n: multimodel.rate(scores[rest & (s["set"] == n) & (s["kind"] == "free")]) for n in range(len(SETS))}
    sizes, controls = [r["total"] for r in types.values()], [r["total"] for r in free.values()]
    printed = (weighted([PRINTED[n][k] for n, k in types], sizes), weighted(SPECIFICITY, controls))
    own = (sum(r["called_cancer"] for r in types.values()) / sum(sizes), 1 - sum(r["called_cancer"] for r in free.values()) / sum(controls))
    return {"printed": printed, "own": own, "status": later_rules.gate(printed, own),
            "by type": {f"set {n + 1}, {k}": r | {"printed": PRINTED[n][k]} for (n, k), r in types.items()}, "cancer-free": {f"set {n + 1}": r | {"printed": 1 - SPECIFICITY[n]} for n, r in free.items()},
            "breast, set 2": multimodel.rate(scores[rest & (s["set"] == 1) & (s["kind"] == "breast")])}


def scores_of(data, model):
    return rebuilt.index(model, published.columns(data["values"], data["probes"], MIRNAS).astype(np.float64))


def routes(s, draw, model):
    warm, cold, far, old = rivals.warm_data(), rivals.load("GSE59856"), rivals.load("GSE201359"), rivals.load("GSE73002")
    w, c = scores_of(warm, model), scores_of(cold, model)
    built, eight = set(s["chip"][draw]), set(s["chip"])
    return {"GSE211692, without the draw": rebuilt.by_type(warm, w, np.array([x not in built for x in warm["chip"]])), "GSE211692, without the eight datasets": rebuilt.by_type(warm, w, np.array([x not in eight for x in warm["chip"]])),
            "GSE59856": later_rules.by_label(cold, c) | {"all cancers": multimodel.rate(c[later_rules.cancer(cold)])}, "GSE201359": later_rules.by_label(far, scores_of(far, model)),
            "breast": thirteen_cancers.breast(old, scores_of(old, model)), "months": later_rules.by_month(warm, w, built)}


def repeats(s):
    warm, cold = rivals.warm_data(), rivals.load("GSE59856")
    here = later_rules.cancer(warm) & (warm["label"] != rebuilt.UNDETECTED)
    groups = {"cancers, GSE59856": (cold, later_rules.cancer(cold)), "volunteers, GSE59856": (cold, cold["label"] == "healthy control"), "cancers, GSE211692": (warm, here),
              "benign patients": (warm, rivals.benign_of(warm)), "outside controls": (warm, warm["group"] == "outside")}
    inputs = {k: published.columns(d["values"][m], d["probes"], MIRNAS).astype(np.float64) for k, (d, m) in groups.items()}
    rows = []
    for seed in range(SEEDS):
        draw = drawn(s, seed)
        model = fit(s, draw)
        rows.append({"seed": seed, "entry": entry(s, draw, model)["status"], **{k: multimodel.rate(rebuilt.index(model, x)) for k, x in inputs.items()}})
    return {"draws": SEEDS, "passed": sum(r["entry"] == "passed" for r in rows), "totals": {k: rows[0][k]["total"] for k in inputs},
            "called cancer": {k: {f: int(g([r[k]["called_cancer"] for r in rows])) for f, g in (("lowest", min), ("highest", max))} for k in inputs}}


def main():
    loader.require_lock("seven_cancers", PAPER)
    s = samples()
    draw = drawn(s, 0)
    model = fit(s, draw)
    first = entry(s, draw, model)
    result = {"model": {**{k: float(v) for k, v in zip(MIRNAS, model["weights"])}, "low": float(model["low"]), "high": float(model["high"]), "cut": CUT}, "entry": first}
    guard.write_json(SECONDARY / "seven-cancers.json", result | ({"routes": routes(s, draw, model), "repeats": repeats(s)} if first["status"] == "passed" else {}))


if __name__ == "__main__":
    main()
