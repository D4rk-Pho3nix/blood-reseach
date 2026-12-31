import numpy as np

import further_rules
import guard
import later_rules
import loader
import multimodel
import rivals
import thirteen_cancers
from settings import PAPER, SECONDARY

MODELS = {"four pairs, oesophagus": (later_rules.four_pairs, ("GSE122497",), "esophageal squamous cell cancer"), "thirteen cancers": (thirteen_cancers.scores_of, thirteen_cancers.SERIES, None)}


def built_on(series):
    return frozenset().union(*(further_rules.members(s) for s in series))


def cells(name, warm, old, far):
    score, series, kind = MODELS[name]
    built = built_on(series)
    s, first = score(warm), score(old)
    own = later_rules.cancer(warm) if kind is None else warm["label"] == kind
    new, seen = (np.array([(c in built) == wanted for c in d["chip"]]) for d, wanted in ((warm, False), (old, True)))
    names = multimodel.titles("GSE73002")
    title = np.array([names[g] for g in old["gsm"]])
    return {"own cancers, not in the datasets of the model": multimodel.rate(s[own & new]) if (own & new).any() else None,
            "prostate disease": multimodel.rate(first[np.char.startswith(title, further_rules.MIXED)]), "GSE201359": later_rules.by_label(far, score(far)), "breast": thirteen_cancers.breast(old, first),
            "breast cancers in the datasets of the model": {p: {r: int((m & seen).sum()) for r, m in routes.items()} for p, routes in thirteen_cancers.breast_groups(old).items()},
            "months": later_rules.by_month(warm, s, built)}


def main():
    loader.require_lock("completion", PAPER)
    warm, old, far = rivals.warm_data(), rivals.load("GSE73002"), rivals.load("GSE201359")
    guard.write_json(SECONDARY / "completion.json", {n: cells(n, warm, old, far) for n in MODELS})


if __name__ == "__main__":
    main()
