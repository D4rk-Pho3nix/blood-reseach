import re
from collections import defaultdict
from typing import NamedTuple

import joblib
import numpy as np
from scipy.stats import beta

import guard
import linking
import loader
import published
import reproduction
from settings import AUDIT_SETS, BOOTSTRAPS, PERMUTATIONS, SECONDARY, SURGERY

HOSPITAL_NAME = "cancer hospital"
OUTSIDE = ("Yokohama", "geriatrics")
BENIGN = {"prostate": r"prostate", "bone_soft_tissue": r"bone and soft|sarcoma", "breast_ovary": r"breast|ovar"}
SURGERY_NOTE = "supporting: after-surgery samples ran on their own slides; not part of any source difference"


class Scored(NamedTuple):
    chip: str
    status: str
    hospital: str
    benign: str
    calls: tuple


def exact_interval(hits, total):
    low = beta.ppf(0.025, hits, total - hits + 1) if hits else 0.0
    high = beta.ppf(0.975, hits + 1, total - hits) if hits < total else 1.0
    return float(low), float(high)


def _rate(calls):
    hits, total = int(sum(calls)), len(calls)
    return {"called_cancer": hits, "total": total, "share": hits / total, "interval": list(exact_interval(hits, total))}


def rate_table(scored):
    sources, types = defaultdict(list), defaultdict(list)
    for s in scored:
        sources[s.hospital].append(s.calls[0])
        if s.benign:
            types[s.benign].append(s.calls[0])
    return {"sources": {k: _rate(v) for k, v in sorted(sources.items())}, "benign_types": {k: _rate(v) for k, v in sorted(types.items())},
            "samples_with_differing_calls": sum(len(set(s.calls)) > 1 for s in scored), "samples_with_several_copies": sum(len(s.calls) > 1 for s in scored)}


def permutation_test(output, source, permutations=PERMUTATIONS, seed=0):
    hits, inside, n = int(output.sum()), int(source.sum()), len(output)
    observed = output[source].mean() - output[~source].mean()
    drawn = np.random.default_rng(seed).hypergeometric(hits, n - hits, inside, size=permutations)
    shuffled = drawn / inside - (hits - drawn) / (n - inside)
    extreme = int((np.abs(shuffled) >= abs(observed) - 1e-12).sum())
    return {"p": (extreme + 1) / (permutations + 1), "permutations": permutations}


def source_difference(scored, seed=0):
    known = [s for s in scored if s.hospital in (HOSPITAL_NAME, *OUTSIDE)]
    output = np.array([s.calls[0] for s in known], dtype=bool)
    source = np.array([s.hospital == HOSPITAL_NAME for s in known])
    if source.all() or not source.any():
        return {"status": "cannot run", "reason": "only one source left"}
    rng = np.random.default_rng(seed)
    shares = [rng.binomial(part.size, part.mean(), BOOTSTRAPS) / part.size for part in (output[source], output[~source])]
    low, high = np.quantile(shares[0] - shares[1], [0.025, 0.975])
    return {"difference": float(output[source].mean() - output[~source].mean()), "interval": [float(low), float(high)],
            "bootstraps": BOOTSTRAPS, **permutation_test(output, source, seed=seed)}


def confounder_status(scored):
    for state in ("cancer", "cancer-free"):
        places = {s.hospital for s in scored if s.status == state}
        if len(places) < 2:
            return {"status": "cannot run", "reason": f"every {state} sample comes from one source: {', '.join(sorted(places))}"}
    return {"status": "can run"}


def without_training(scored, training):
    left = [s for s in scored if s.chip not in training]
    return {"overlap": len(scored) - len(left), "remaining": len(left), "rates": rate_table(left), "source_difference": source_difference(left)}


def benign_type(row):
    text = " ".join(part.split(":", 1)[1] for part in row["labels"].split(";") if linking.status(part.split(":", 1)[1]) == "cancer-free")
    return next((name for name, pattern in BENIGN.items() if re.search(pattern, text, re.I)), "")


def _calls_by_series(caller):
    return {s: dict(zip(gsm, caller(s, values, probes))) for s in AUDIT_SETS for gsm, probes, values in [loader.load(s)]}


def _ordered_copies(row):
    copies = [r.split(":") for r in row["records"].split(";")]
    usable = [c for c in copies if c[0] in AUDIT_SETS]
    return sorted(usable, key=lambda c: (c[0] != "GSE211692", int(re.search(r"\d+", c[0])[0])))


def _usable(row):
    states = set(row["status"].split(";"))
    return row["chip"] and not row["exclusion"] and "cancer-free" in states and not states & {"cancer", "mixed"}


def cancer_free_samples(rows, calls):
    scored = []
    for row in filter(_usable, rows):
        copies = _ordered_copies(row)
        if copies:
            scored.append(Scored(row["chip"], "cancer-free", row["hospital"], benign_type(row), tuple(bool(calls[s][g]) for s, g in copies)))
    return scored


def cancer_samples(rows):
    return [Scored(r["chip"], "cancer", HOSPITAL_NAME, "", ()) for r in rows if r["chip"] and r["status"] == "cancer" and _ordered_copies(r)]


def surgery_result(calls):
    records = reproduction.records_of("GSE137140")
    return {"mark": "supporting", "note": SURGERY_NOTE, **_rate([bool(c) for g, c in calls["GSE137140"].items() if records[g].label == SURGERY])}


def lung_overlap(scored):
    in_set = {r.chip for r in reproduction.records_of("GSE137140").values()}
    controls = sum(r.status == "cancer-free" for r in reproduction.records_of("GSE137140").values())
    inside = sum(s.chip in in_set for s in scored)
    repeated = without_training(scored, in_set)
    return {**repeated, "overlap": [max(0, 208 - (controls - inside)), min(208, inside)], "removed": inside,
            "note": "the 208 discovery controls are not marked in GEO; the rates leave out every GSE137140 sample"}


def audit_model(caller, training, rows):
    calls = _calls_by_series(caller)
    scored = cancer_free_samples(rows, calls)
    return {"distinct_cancer_free_samples": len(scored), "rates": rate_table(scored), "source_difference": source_difference(scored),
            "partial_confounder_test": confounder_status(scored + cancer_samples(rows)),
            "without_training_samples": training(scored) if callable(training) else without_training(scored, training),
            "after_surgery": surgery_result(calls)}


def models():
    p804, p008 = (joblib.load(reproduction.MODELS / f"{n}.joblib") for n in ("p804", "p008"))
    chip = {g: r.chip for g, r in reproduction.records_of("GSE211692").items()}
    trained = {chip[g] for g in reproduction.list_labels("meta_train_full.csv")}

    def p008_calls(_, values, probes):
        where = {p: i for i, p in enumerate(probes)}
        x = reproduction.filled(np.asarray(values)[:, [where[p] for p in p008["probes"]]])
        return reproduction.p008_call(p008, reproduction.combat_new_batch(p008["reference"], np.where(np.isnan(x), p008["mean"], x)))

    return {"mirbit": (lambda _, v, p: published.mirbit(published.columns(v, p, published.MIRBIT_NAMES)), trained),
            "lung": (lambda _, v, p: published.lung_call(published.lung_index(published.columns(v, p, published.LUNG_WEIGHTS))), lung_overlap),
            "p804": (lambda _, v, p: reproduction.p804_call(p804, published.columns(v, p, p804["mirnas"])), set(p804["training_chips"])),
            "p008": (p008_calls, set(p008["training_chips"]))}


if __name__ == "__main__":
    reproduced, rows = guard.read_json(SECONDARY / "reproduction.json"), linking.read_map()
    result = {}
    for key, (caller, training) in models().items():
        passed = reproduced[key]["status"] == "passed"
        result[key] = {"name": reproduced[key]["name"], **(audit_model(caller, training, rows) if passed else {"status": "not audited: reproduction failed"})}
        print(key, {k: (v["called_cancer"], v["total"]) for k, v in result[key].get("rates", {}).get("sources", {}).items()}, flush=True)
    guard.write_json(SECONDARY / "audit.json", result)
