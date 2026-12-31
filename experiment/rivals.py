import re

import joblib
import numpy as np

import audit
import crossroute
import final_test
import guard
import linking
import loader
import multimodel
import normalisation
import published
import reproduction
import robustness
import training
from settings import PAPER, SECONDARY, UNDETECTED_LOG2

TYPES = {"pancreatic cancer": "pancreatic cancer", "biliary tract cancer": "biliary tract cancer", "colorectal cancer": "colon cancer", "gastric cancer": "stomach cancer",
         "esophageal squamous cell cancer": "esophagus cancer", "hepatocellular cancer": "liver cancer"}
LUNG = multimodel.Model({n.removeprefix("hsa-"): w for n, w in published.LUNG_WEIGHTS.items()}, published.LUNG_CONSTANT, "GSE137140", "", "", (), "lung cancer")
INDICES = {**multimodel.MODELS, "lung 2020": LUNG, "pancreatic and biliary": crossroute.model()}
SMALLEST_MONTH = 5


def scan_months(series):
    rows = guard.read_json(crossroute.metadata_file(series))
    names = next(v for k, v in rows if k == "!Sample_geo_accession")
    files = next(v for k, v in rows if k == "!Sample_supplementary_file")
    return {g: m[1] if (m := re.search(r"_(20\d{4})\d\d_", f)) else "" for g, f in zip(names, files)}


def load(series):
    gsm, probes, values = loader.load(series)
    records = {r.gsm: r for r in linking.read_records(crossroute.metadata_file(series))}
    months = scan_months(series)
    return {"gsm": np.array(gsm), "probes": list(probes), "values": np.asarray(values), "chip": np.array([records[g].chip or "" for g in gsm]),
            "label": np.array([records[g].label for g in gsm]), "month": np.array([months[g] for g in gsm])}


def warm_data():
    data = load("GSE211692")
    _, groups, _, chips, _ = training.eligible()
    group = dict(zip(chips.tolist(), groups.tolist()))
    sex = crossroute.characteristic("GSE211692", "sex")
    stage = crossroute.characteristic("GSE211692", "stage")
    return data | {"group": np.array([group.get(c, "") for c in data["chip"]]), "men": np.array([sex[g] == "Male" for g in data["gsm"]]), "stage": np.array([stage[g] for g in data["gsm"]])}


def benign_of(warm):
    return ~np.isin(warm["group"], ["", "cancer", "outside"])


def known(scores):
    return scores[~np.isnan(scores)]


def compare(cancers, free):
    return {"auc": multimodel.auc(known(cancers), known(free)), "at 95% specificity": robustness.ceiling(known(cancers), known(free)), "cancers": multimodel.rate(cancers), "free": multimodel.rate(free)}


def breast(warm):
    scores, benign = multimodel.index(INDICES["breast 2016"], warm["values"], warm["probes"]), benign_of(warm)
    groups = {"all benign patients": benign, "benign, men": benign & warm["men"], "benign, women": benign & ~warm["men"], "benign, breast or ovary disease": warm["group"] == "breast_ovary",
              "outside controls": warm["group"] == "outside"}
    kinds = [k for k in np.unique(warm["label"]) if linking.status(k) == "cancer"]
    own = scores[warm["label"] == "breast cancer"]
    return {"called": {**{k: multimodel.rate(scores[warm["label"] == k]) for k in kinds}, **{k: multimodel.rate(scores[m]) for k, m in groups.items()}},
            "breast cancer against": {k: compare(own, scores[m]) for k, m in groups.items() if k != "benign, men"}}


def release(warm):
    old = load("GSE73002")
    place = {c: i for i, c in enumerate(warm["chip"])}
    pairs = np.array([(i, place[c]) for i, c in enumerate(old["chip"]) if c in place])
    calls = {n: [multimodel.index(m, d["values"][rows], d["probes"]) for d, rows in ((old, pairs[:, 0]), (warm, pairs[:, 1]))] for n, m in INDICES.items()}
    result = {}
    for name, (a, b) in calls.items():
        both = ~np.isnan(a) & ~np.isnan(b)
        result[name] = {"equal": audit._rate(((a >= 0) == (b >= 0))[both].tolist()), "called_release_20": int((a[both] >= 0).sum()), "called_release_21": int((b[both] >= 0).sum()),
                        "median_shift": float(np.median((a - b)[both]))}
    a, b = (published.mirbit(published.columns(d["values"][rows], d["probes"], published.MIRBIT_NAMES)) for d, rows in ((old, pairs[:, 0]), (warm, pairs[:, 1])))
    result["miRBiT"] = {"equal": audit._rate((a == b).tolist()), "called_release_20": int(a.sum()), "called_release_21": int(b.sum()), "median_shift": None}
    return {"chips": len(pairs), "models": result}


def by_period(called, periods, chosen, smallest):
    return {p: audit._rate(called[chosen & (periods == p)].tolist()) for p in np.unique(periods[chosen]) if p and (chosen & (periods == p)).sum() >= smallest}


def scans(warm):
    votes = published.mirbit(published.columns(warm["values"], warm["probes"], published.MIRBIT_NAMES))
    year = np.array([m[:4] for m in warm["month"]])
    cancer = np.array([linking.status(k) == "cancer" for k in warm["label"]])
    result = {"miRBiT by year": {k: by_period(votes, year, m, SMALLEST_MONTH) for k, m in {"cancers": cancer, "benign patients": benign_of(warm), "outside controls": warm["group"] == "outside"}.items()}}
    result["indices by month"] = {n: by_period(multimodel.index(m, warm["values"], warm["probes"]) >= 0, warm["month"], warm["label"] == m.type_minus20, SMALLEST_MONTH)
                                  for n, m in INDICES.items() if n in crossroute.FOUR}
    old, trained = load("GSE73002"), set(warm["chip"].tolist())
    names = multimodel.titles("GSE73002")
    new = np.array([names[g].startswith("TS_B") and c not in trained for g, c in zip(old["gsm"], old["chip"])])
    inputs = published.columns(old["values"], old["probes"], published.MIRBIT_NAMES)
    result["miRBiT, GSE73002 -20 C, not in training"] = by_period(published.mirbit(inputs), old["month"], new & ~np.isnan(inputs).any(1), SMALLEST_MONTH)
    return result


def reverse_ranking(warm, cold):
    own, there = (multimodel.index(INDICES["pancreatic and biliary"], d["values"], d["probes"]) for d in (cold, warm))
    free = {"benign patients, -20 C": benign_of(warm), "outside controls, -80 C": warm["group"] == "outside"}
    return {k: {"own data, healthy volunteers": compare(own[cold["label"] == k], own[cold["label"] == "healthy control"]), **{f: compare(there[warm["label"] == k], there[m]) for f, m in free.items()}} for k in crossroute.TARGETS}


def across_types(warm, cold):
    scores = {n: [multimodel.index(m, d["values"], d["probes"]) for d in (warm, cold)] for n, m in INDICES.items()}
    pairs = {n: {a: {"-20 C": multimodel.rate(w[warm["label"] == a]), "-80 C": multimodel.rate(c[cold["label"] == b])} for a, b in TYPES.items()} for n, (w, c) in scores.items()}
    inside = {n: compare(scores[n][0][warm["label"] == INDICES[n].type_minus20], scores[n][0][benign_of(warm)]) for n in crossroute.FOUR}
    return {"calls": pairs, "inside -20 C": inside}


def saved_models(cold, warm):
    places = {p: i for i, p in enumerate(cold["probes"])}
    result = {}
    for arm in ("outside_only", "mixed_controls", "hospital_only"):
        saved = joblib.load(reproduction.MODELS / f"final-{arm}.joblib")
        shared = [p for p in saved["probes"] if p in places]
        filled = lambda x: np.where(np.isnan(x), np.float32(UNDETECTED_LOG2), x)
        here = filled(cold["values"][:, [places[p] for p in shared]])
        column = [saved["probes"].index(p) for p in shared]
        target = normalisation.profile(filled(warm["values"][warm["group"] != ""][:, [warm["probes"].index(p) for p in shared]]))
        for version, x in (("as deposited", here), ("value distribution of GSE211692", normalisation.mapped(here, target))):
            full = np.tile(saved["model"][0].mean_, (len(x), 1)).astype(np.float32)
            full[:, column] = x
            odds = final_test.cutoff.log_odds(saved["model"].predict_proba(full)[:, 1])
            cancer, healthy = np.isin(cold["label"], list(TYPES.values())), cold["label"] == "healthy control"
            result[f"{arm}, {version}"] = {"absent": len(saved["probes"]) - len(shared), "auc": multimodel.auc(odds[cancer], odds[healthy]),
                                           **{cut_name: {"cancers": audit._rate((odds[cancer] >= cut).tolist()), "healthy": audit._rate((odds[healthy] >= cut).tolist()),
                                                         "by_type": {k: audit._rate((odds[cold["label"] == k] >= cut).tolist()) for k in TYPES.values()}} for cut_name, cut in (("fixed", 0.0), ("learned", saved["cut"]))}}
    return result


def marker(data):
    pair = published.columns(data["values"], data["probes"], ["hsa-miR-451a", "hsa-miR-23a-3p"])
    return pair[:, 0] - pair[:, 1]


def marker_overlap(warm, cold):
    level, other = marker(warm), marker(cold)
    far = load("GSE201359")
    sick = far["label"] == "UC"
    result = {"blank in GSE201359": {"cancers": int(sick.sum()), "blank": int(np.isnan(marker(far)[sick]).sum())}}
    back = "pancreatic and biliary"
    for title, name, a, b in (*((n, n, INDICES[n].type_minus20, multimodel.MINUS80[n]) for n in multimodel.MINUS80), *((k, back, k, k) for k in crossroute.TARGETS)):
        mine, theirs = warm["label"] == a, cold["label"] == b
        s, t = (multimodel.index(INDICES[name], d["values"], d["probes"]) for d in (warm, cold))
        low, high = crossroute.overlap(level[mine], other[theirs], 5)
        near, far_side = (multimodel.rate(x[m & (v >= low) & (v <= high)]) for x, m, v in ((s, mine, level), (t, theirs, other)))
        gap = crossroute.gap(*(crossroute.count(r) for r in ((far_side, near) if name == back else (near, far_side))))
        result[title] = {"median": [float(np.nanmedian(level[mine])), float(np.nanmedian(other[theirs]))], "range": [low, high], "-20 C": near, "-80 C": far_side, "gap": gap}
    return result


def by_stage(warm):
    return {n: {s: multimodel.rate(multimodel.index(INDICES[n], warm["values"], warm["probes"])[(warm["label"] == INDICES[n].type_minus20) & (warm["stage"] == s)])
                for s in np.unique(warm["stage"][warm["label"] == INDICES[n].type_minus20])} for n in crossroute.FOUR}


def main():
    loader.require_lock("rivals", PAPER)
    warm = warm_data()
    cold = load("GSE59856")
    result = {"breast": breast(warm), "release": release(warm), "scans": scans(warm), "reverse_ranking": reverse_ranking(warm, cold), "across_types": across_types(warm, cold),
              "saved_models": saved_models(cold, warm), "marker": marker_overlap(warm, cold), "stage": by_stage(warm)}
    guard.write_json(SECONDARY / "rivals.json", result)


if __name__ == "__main__":
    main()
