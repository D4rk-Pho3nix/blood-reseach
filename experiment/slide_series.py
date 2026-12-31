import re

import numpy as np

import crossroute
import guard
import linking
import loader
import multimodel
import periods
import published
import rivals
from settings import PAPER, SECONDARY

EARLY = "SH3X"
SMALLEST = 5
OWN = {"oesophagus": "esophagus cancer", "liver": "liver cancer", "stomach": "stomach cancer"}
MARKER = "hsa-miR-4257"


def slide(chip):
    return chip.split("_")[0]


def split(chips):
    return np.array(["early" if c.startswith(EARLY) else "late" for c in chips])


def file_names(series):
    rows = guard.read_json(crossroute.metadata_file(series))
    return dict(zip(next(v for k, v in rows if k == "!Sample_geo_accession"), next(v for k, v in rows if k == "!Sample_supplementary_file")))


def chips_from_files(series, samples):
    files = file_names(series)
    return np.array([m[1] if (m := re.search(r"_(SH[0-9A-Z]{5}(?:_[^_.]+)?)", files[g])) else "" for g in samples])


def calls(data, scores, part):
    return {n: {f"{label}, {p}": multimodel.rate(s[(data["label"] == label) & (part == p)]) for label in np.unique(data["label"]) for p in ("early", "late") if ((data["label"] == label) & (part == p)).any()}
            for n, s in scores.items()}


def ranking(data, scores, part):
    cancer = np.array([linking.status(k) == "cancer" for k in data["label"]])
    healthy, benign, late = np.char.find(data["label"].astype(str), "healthy") >= 0, ~cancer, part == "late"
    result = {}
    for name, kind in OWN.items():
        s, own = scores[name], (data["label"] == kind) & late
        groups = {"volunteers, early": healthy, "benign patients, late": benign & ~healthy & late, "other cancers, late": cancer & late & (data["label"] != kind)}
        result[name] = {"own": int(own.sum()), "against": {g: {"samples": int(m.sum()), "auc": multimodel.auc(rivals.known(s[own]), rivals.known(s[m]))} for g, m in groups.items()}}
    s, own, series = scores["pancreatic and biliary"], np.isin(data["label"], crossroute.TARGETS), np.array([c[:5] for c in data["chip"]])
    inside = {k: {"own": int((own & (series == k)).sum()), "volunteers": int((healthy & (series == k)).sum()), "auc": multimodel.auc(rivals.known(s[own & (series == k)]), rivals.known(s[healthy & (series == k)]))}
              for k in np.unique(series) if min((own & (series == k)).sum(), (healthy & (series == k)).sum()) >= SMALLEST}
    return {"own cancers": result, "pancreatic and biliary inside one series": inside}


def shared_slides(data):
    slides = {slide(c) for c in data["chip"]}
    old = rivals.load("GSE73002")
    files = file_names("GSE73002")
    day = lambda g: m[1] if (m := re.search(r"_(20\d{6})_", files[g])) else ""
    common, series = {}, {}
    for g, c in zip(old["gsm"], old["chip"]):
        if slide(c) in slides:
            common.setdefault(slide(c), set()).add(day(g))
        if slide(c).startswith(EARLY):
            series.setdefault(slide(c)[:5], set()).add(day(g))
    first = min(day(g) for g, t in multimodel.titles("GSE73002").items() if t.startswith("TS_") and day(g))
    return {"shared": {k: sorted(v) for k, v in common.items()}, "days of the early series": {k: sorted(v) for k, v in series.items()}, "first -20 C sample": first}


def sarcomas(warm):
    s = periods.votes(warm)
    cancer, sarcoma = np.array([linking.status(k) == "cancer" for k in warm["label"]]), warm["label"] == "bone and soft tissue sarcomas"
    source = {r.chip for part in ("GPL18941", "GPL21263") for r in linking.read_records(crossroute.metadata_file(f"GSE124158-{part}"))}
    return {"sarcomas": multimodel.rate(s[sarcoma]), "other cancers": multimodel.rate(s[cancer & ~sarcoma]), "sarcomas in GSE124158": sum(c in source for c in warm["chip"][sarcoma])}


def main():
    loader.require_lock("slide_series", PAPER)
    data = rivals.load("GSE59856")
    data["chip"] = chips_from_files("GSE59856", data["gsm"])
    assert all(data["chip"])
    scores, part = periods.scores_of(data), split(data["chip"])
    marker = published.columns(data["values"], data["probes"], [MARKER])[:, 0]
    keys = [f"{a}, {b}" for a, b in zip(data["label"], part)]
    both = {}
    for c, k in zip(data["chip"], data["label"]):
        both.setdefault(slide(c), set()).add("cancer" if linking.status(k) == "cancer" else "volunteer" if "healthy" in k else "benign")
    guard.write_json(SECONDARY / "slide-series.json", {
        "groups": {k: keys.count(k) for k in sorted(set(keys))}, "calls": calls(data, scores, part), "ranking": ranking(data, scores, part),
        "miR-4257 median": {k: float(np.nanmedian(marker[np.array(keys) == k])) for k in sorted(set(keys))},
        "slides": {"all": len(both), "cancer and volunteer": sorted(k for k, v in both.items() if {"cancer", "volunteer"} <= v), "cancer and benign": sorted(k for k, v in both.items() if {"cancer", "benign"} <= v)},
        "shared_slides": shared_slides(data), "sarcomas": sarcomas(rivals.warm_data())})


if __name__ == "__main__":
    main()
