import numpy as np

import further_rules
import guard
import later_rules
import loader
import multimodel
import published
import rebuilt
import rivals
import slide_series
import thirteen_cancers
from periods import SMALLEST
from settings import PAPER, SECONDARY


def votes(data):
    x = published.columns(data["values"], data["probes"], published.MIRBIT_NAMES)
    total = sum((x[:, 2 * i] > x[:, 2 * i + 1]).astype(float) for i in range(len(published.MIRBIT_RULES)))
    return np.where(np.isnan(x).any(1), np.nan, total)


def compared(scores, ill, well):
    first, second = rivals.known(scores[ill]), rivals.known(scores[well])
    return {"cancers": len(first), "others": len(second), "auc": multimodel.auc(first, second)}


def by_month(warm, scores, ill, well):
    seen = ~np.isnan(scores)
    usable = [m for m in np.unique(warm["month"]) if m and min((g & seen & (warm["month"] == m)).sum() for g in (ill, well)) >= SMALLEST]
    return {m: compared(scores, ill & (warm["month"] == m), well & (warm["month"] == m)) for m in usable}


def counts(scores, groups):
    return {g: {str(n): int((scores[m] == n).sum()) for n in range(5)} for g, m in groups.items()}


def first_route():
    warm = rivals.warm_data()
    cancer, benign, outside = later_rules.cancer(warm), rivals.benign_of(warm), warm["group"] == "outside"
    built = np.isin(warm["chip"], list(further_rules.members(rebuilt.BUILT_FROM)))
    whole = np.ones(len(cancer), bool)
    models = {"mirbit": (votes(warm), cancer, whole), "thirteen": (thirteen_cancers.scores_of(warm), cancer, whole), "p804": (rebuilt.scores_of(warm), cancer & (warm["label"] != rebuilt.UNDETECTED), ~built)}
    result = {name: {"benign": compared(s, ill & kept, benign & kept), "outside": compared(s, ill & kept, outside & kept), "months": by_month(warm, s, ill & kept, benign & kept)} for name, (s, ill, kept) in models.items()}
    return result | {"votes": counts(models["mirbit"][0], {"cancers": cancer, "benign patients": benign, "outside controls": outside})}


def second_route():
    near, far = rivals.load("GSE59856"), rivals.load("GSE201359")
    part = slide_series.split(slide_series.chips_from_files("GSE59856", near["gsm"]))
    ill, healthy = later_rules.cancer(near), near["label"] == "healthy control"
    benign, s, t = ~ill & ~healthy, votes(near), votes(far)
    sick = far["label"] == "UC"
    return {"GSE59856": {"volunteers": compared(s, ill, healthy), "benign patients": compared(s, ill, benign), "early cancers, volunteers": compared(s, ill & (part == "early"), healthy), "late cancers, benign patients": compared(s, ill & (part == "late"), benign)},
            "GSE201359": {"controls": compared(t, sick, ~sick)}, "votes": counts(s, {"cancers": ill, "volunteers": healthy, "benign patients": benign}) | counts(t, {"cancers, GSE201359": sick, "controls, GSE201359": ~sick})}


if __name__ == "__main__":
    loader.require_lock("inside_route", PAPER)
    guard.write_json(SECONDARY / "inside-route.json", {"GSE211692": first_route(), "miRBiT, -80 C": second_route()})
