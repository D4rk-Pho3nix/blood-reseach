import numpy as np

import guard
import later_rules
import loader
import multimodel
import rivals
import slide_series
import thirteen_cancers
from settings import PAPER, SECONDARY


def compared(scores, own, others):
    return {g: {"own": int(own[k].sum()), "samples": int(m.sum()), "auc": multimodel.auc(rivals.known(scores[own[k]]), rivals.known(scores[m]))} for g, (k, m) in others.items()}


def main():
    loader.require_lock("late_series", PAPER)
    data = rivals.load("GSE59856")
    part = slide_series.split(slide_series.chips_from_files("GSE59856", data["gsm"]))
    cancer, healthy, late = later_rules.cancer(data), data["label"] == "healthy control", part == "late"
    benign, oesophagus = ~cancer & ~healthy, data["label"] == "esophagus cancer"
    assert (part[healthy] == "early").all() and late[benign].all() and late[oesophagus].all()
    own = {"all": cancer, "early": cancer & ~late, "late": cancer & late, "oesophagus": oesophagus}
    guard.write_json(SECONDARY / "late-series.json", {
        "thirteen cancer types": compared(thirteen_cancers.scores_of(data), own, {"all cancers, volunteers": ("all", healthy), "all cancers, benign patients": ("all", benign), "early cancers, volunteers": ("early", healthy), "late cancers, volunteers": ("late", healthy), "late cancers, benign patients": ("late", benign)}),
        "four pairs, oesophagus": compared(later_rules.four_pairs(data), own, {"volunteers": ("oesophagus", healthy), "benign patients, late": ("oesophagus", benign), "other cancers, late": ("oesophagus", cancer & late & ~oesophagus)})})


if __name__ == "__main__":
    main()
