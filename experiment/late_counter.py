import sys

import numpy as np

import further_rules
import guard
import later_rules
import loader
import multimodel
import rebuilt
import rivals
import same_month
import surgery
import thirteen_cancers
from settings import PAPER, SECONDARY

LIVER = {"hepatitis": "chronic hepatitis", "cirrhosis": "liver cirrhosis"}
BUILT = {"thirteen cancer types": thirteen_cancers.SERIES, "rebuilt four-microRNA model": (rebuilt.BUILT_FROM,), "oesophagus, four pairs": ("GSE122497",),
         **{n: (s,) for n, s in further_rules.BUILT_ON.items() if n != further_rules.STRICT}}


def scores_of(data):
    late = {n: s for n, s in further_rules.scores_of(data).items() if n != further_rules.STRICT}
    return {"thirteen cancer types": thirteen_cancers.scores_of(data), "rebuilt four-microRNA model": rebuilt.scores_of(data), "oesophagus, four pairs": later_rules.four_pairs(data), **late}


def around_surgery(score=scores_of):
    data = rivals.load("GSE137140")
    return {n: {part: {**multimodel.rate(s[m]), "median": float(np.nanmedian(s[m]))} for part, m in (("before", data["label"] == surgery.BEFORE), ("after", data["label"] == surgery.AFTER))} for n, s in score(data).items()}


def liver(score=scores_of):
    data, names = rivals.load("GSE113740"), multimodel.titles("GSE113740")
    title = np.char.lower(np.array([names[g] for g in data["gsm"]]))
    parts = {k: np.char.startswith(title, v) for k, v in LIVER.items()}
    return {n: {k: multimodel.rate(s[m]) for k, m in {"all": parts["hepatitis"] | parts["cirrhosis"], **parts}.items()} for n, s in score(data).items()}


def months():
    warm = rivals.warm_data()
    benign, outside, whole = rivals.benign_of(warm), warm["group"] == "outside", np.ones(len(warm["chip"]), bool)
    result = {}
    for n, s in scores_of(warm).items():
        new = ~np.isin(warm["chip"], [c for series in BUILT[n] for c in further_rules.members(series)])
        result[n] = {v: same_month.by_month(s, benign & keep, outside & keep, warm["month"]) for v, keep in (("all", whole), ("without the own series", new))}
    return result


if __name__ == "__main__":
    if sys.argv[1:] == ["pancreatic"]:
        loader.require_lock("late_liver", PAPER)
        name = "pancreatic and biliary"
        guard.write_json(SECONDARY / "late-liver.json", liver(lambda data: {name: multimodel.index(rivals.INDICES[name], data["values"], data["probes"])}))
    else:
        loader.require_lock("late_counter", PAPER)
        guard.write_json(SECONDARY / "late-counter.json", {"surgery": around_surgery(), "liver disease": liver(), "same months": months()})
