import numpy as np

import crossroute
import further_rules
import guard
import late_counter
import later_rules
import loader
import multimodel
import periods
import rebuilt
import rivals
import thirteen_cancers
from settings import PAPER, SECONDARY

TYPES = {"oesophagus, four pairs": ("esophageal squamous cell cancer", "esophagus cancer"), "one microRNA, stomach": ("gastric cancer", "stomach cancer")}


def outside(data, series):
    return ~np.isin(data["chip"], [c for s in series for c in further_rules.members(s)])


def groups(warm, cold):
    ill, far = later_rules.cancer(warm), later_rules.cancer(cold)
    chosen = {"miRBiT": (ill, far), "thirteen cancer types": (ill & outside(warm, thirteen_cancers.SERIES), far),
              "rebuilt four-microRNA model": (ill & (warm["label"] != rebuilt.UNDETECTED) & outside(warm, (rebuilt.BUILT_FROM,)), far)}
    return chosen | {n: (warm["label"] == a, cold["label"] == b) for n, (a, b) in TYPES.items()}


def scores_of(data):
    return {"miRBiT": periods.votes(data), **late_counter.scores_of(data)}


def shared(first, second):
    (s, level), (t, other) = first, second
    low, high = crossroute.overlap(level, other, 5)
    near, far = (multimodel.rate(x[(v >= low) & (v <= high)]) for x, v in ((s, level), (t, other)))
    return {"median": [float(np.nanmedian(level)), float(np.nanmedian(other))], "range": [low, high], "-20 C": near, "-80 C": far, "gap": crossroute.gap(crossroute.count(near), crossroute.count(far))}


def people(series, sex, data, chosen, scores):
    sexes, ages = (crossroute.characteristic(series, c) for c in (sex, "age"))
    men, age = np.array([sexes[g].lower().startswith("m") for g in data["gsm"]]), np.array([crossroute.years(ages[g]) for g in data["gsm"]])
    return crossroute.by_age_and_sex(scores[chosen], men[chosen], age[chosen])


def main():
    loader.require_lock("late_marker", PAPER)
    warm, cold, old = rivals.warm_data(), rivals.load("GSE59856"), rivals.load("GSE73002")
    s, t, u = (scores_of(d) for d in (warm, cold, old))
    level, other, third = (rivals.marker(d) for d in (warm, cold, old))
    chosen, mixed = groups(warm, cold), old["label"] == "prostate disease"
    own = warm["label"] == "prostate cancer"
    marker = {n: shared((s[n][a], level[a]), (t[n][b], other[b])) for n, (a, b) in chosen.items()} | {"prostate": shared((s["prostate"][own], level[own]), (u["prostate"][mixed], third[mixed]))}
    ages = {n: {"-20 C": people("GSE211692", "sex", warm, a, s[n]), "-80 C": people("GSE59856", "gender", cold, b, t[n])} for n, (a, b) in chosen.items()}
    guard.write_json(SECONDARY / "late-marker.json", {"marker": marker, "age and sex": ages})


if __name__ == "__main__":
    main()
