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

MARKERS = ("miR-5100", "miR-1343-3p", "miR-6087")


def built_by(name):
    return set() if name == "miRBiT" else {r.chip for r in linking.read_records(crossroute.metadata_file(rivals.INDICES[name].series))}


def by_month(scores, first, second, months):
    known = ~np.isnan(scores)
    result = {}
    for m in np.unique(months):
        a, b = (scores[g & known & (months == m)] for g in (first, second))
        if m and min(len(a), len(b)) >= periods.SMALLEST:
            result[m] = {"-20 C": multimodel.rate(a), "-80 C": multimodel.rate(b), "auc_of_route": multimodel.auc(a, b)}
    return result


def routes(warm, scores):
    cancer = np.array([linking.status(k) == "cancer" for k in warm["label"]])
    benign, outside, result = rivals.benign_of(warm), warm["group"] == "outside", {}
    for name, s in scores.items():
        built = built_by(name)
        new = np.array([c not in built for c in warm["chip"]])
        others = cancer & (warm["label"] != periods.OWN.get(name, ""))
        result[name] = {part: {version: by_month(s, a & keep, outside & keep, warm["month"]) for version, keep in (("all", np.full(len(s), True)), ("without the own series", new))}
                        for part, a in (("benign patients", benign), ("other cancers", others))}
        result[name]["outside controls by month"] = periods.monthly(s, outside & new, warm["month"])
    return result


def markers(warm):
    second = rivals.load("GSE201359")
    sides = {"GSE211692": (warm, warm["label"] == "bladder cancer"), "GSE201359": (second, second["label"] == "UC")}
    result = {}
    for name in MARKERS:
        for series, (data, cancer) in sides.items():
            x = published.columns(data["values"], data["probes"], [f"hsa-{name}"])[:, 0]
            x = np.where(np.isnan(x), np.nanmin(data["values"]), x)
            result.setdefault(name, {})[series] = multimodel.auc(x[cancer], x[~cancer])
    return result


def main():
    loader.require_lock("same_month", PAPER)
    warm = rivals.warm_data()
    guard.write_json(SECONDARY / "same-month.json", {"routes": routes(warm, periods.scores_of(warm)), "markers": markers(warm)})


if __name__ == "__main__":
    main()
