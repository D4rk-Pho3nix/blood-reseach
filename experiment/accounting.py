from collections import Counter

import numpy as np

import audit
import guard
import linking
import loader
import multimodel
import periods
import rivals
import thirteen_cancers
import training
from settings import SECONDARY

DATASETS = ("GSE211692", "GSE122497", "GSE113486", "GSE113740", "GSE164174", "GSE139031", "GSE106817", "GSE137140", "GSE112264", "GSE73002", "GSE59856", "GSE201359")


def reconcile(audited, trained, in_reference):
    alone = audited - trained
    return {"audit": len(audited), "experiment": len(trained), "both": len(audited & trained), "audit_only_not_in_GSE211692": len(alone - in_reference),
            "audit_only_other": len(alone & in_reference), "experiment_only": len(trained - audited)}


def with_blanks(rate, called):
    blank = rate["left_out_blank"]
    hits, total = rate["called_cancer"] + called * blank, rate["total"] + blank
    return {"called_cancer": hits, "total": total, "interval": list(audit.exact_interval(hits, total))}


def split_by_membership(chips, scores, inside):
    member = np.array([c in inside for c in chips])
    return {"in the datasets": multimodel.rate(scores[member]), "outside them": multimodel.rate(scores[~member])}


def benign_by_dataset():
    warm = rivals.warm_data()
    benign = periods.groups_of(warm)["benign patients"]
    inside = set().union(*(rivals.load(series)["chip"] for series in thirteen_cancers.SERIES))
    return split_by_membership(warm["chip"][benign], thirteen_cancers.scores_of(warm)[benign], inside)


def samples():
    rows = linking.read_map()
    states = {id(r): set(r["status"].split(";")) for r in rows}
    free = [r for r in rows if "cancer-free" in states[id(r)]]
    coded = [r for r in free if r["chip"]]
    clear = [r for r in coded if audit._usable(r)]
    audited = [r for r in clear if audit._ordered_copies(r)]
    shared_label = sum("GSE73002:prostate disease" in r["labels"] for r in clear)
    _, groups, _, chips, _ = training.eligible()
    reference = {r.chip for r in audit.reproduction.records_of("GSE211692").values()}
    hospital = {r["chip"]: r["hospital"] for r in rows if r["chip"]}
    trained = {h: {c for c, g in zip(chips.tolist(), groups) if g != "cancer" and hospital[c] == h} for h in (audit.HOSPITAL_NAME, *audit.OUTSIDE)}
    by_source = {h: {r["chip"] for r in audited if r["hospital"] == h} for h in trained}
    return {"map_rows": len(rows), "with_a_cancer_free_label": len(free), "without_chip_code": len(free) - len(coded),
            "also_cancer_or_mixed_label": len(coded) - len(clear), "cancer_and_benign_under_one_label": shared_label, "only_in_series_outside_the_audit": len(clear) - len(audited) - shared_label, "audited": len(audited),
            "audited_by_source": dict(Counter(r["hospital"] for r in audited)),
            "audit_against_experiment": {h: reconcile(by_source[h], trained[h], reference) for h in trained},
            "experiment": {str(g): int(n) for g, n in Counter(groups).items()}}


def blanks():
    models, robust, kojima, shimomura = (guard.read_json(SECONDARY / f"{n}.json") for n in ("multi-model", "robustness", "storage-kojima", "storage-shimomura"))
    rows = {f"{n}, -80 C cancers": (models[n]["minus80"]["cancers"], True) for n in ("oesophagus", "liver", "stomach", "bladder")}
    rows |= {"miRBiT, GSE59856 cancers": (kojima["all_cancers"]["mirbit"], True),
             "miRBiT, GSE73002 -20 C breast cancer": (shimomura["groups"]["breast_cancer_minus20"]["mirbit"], False),
             "miRBiT, GSE73002 -80 C breast cancer": (shimomura["groups"]["breast_cancer_minus80"]["mirbit"], True),
             "breast 2016, GSE73002 -20 C breast cancer": (robust["breast 2016"]["GSE73002"]["breast cancer, -20 C (test)"], False)}
    return {k: {"complete": r, "blanks_against_our_claim": with_blanks(r, called)} for k, (r, called) in rows.items()}


def blank_share(series):
    gsm, probes, values = loader.load(series)
    return {"samples": len(gsm), "microRNAs": len(probes), "blank_percent": float(100 * np.isnan(np.asarray(values)).mean())}


if __name__ == "__main__":
    result = {"samples": samples(), "blanks": blanks(), "benign patients and the model for 13 cancer types": benign_by_dataset(), "datasets": {s: blank_share(s) for s in DATASETS}}
    guard.write_json(SECONDARY / "accounting.json", result)
    print(result["samples"], *result["blanks"].items(), *result["datasets"].items(), sep="\n")
