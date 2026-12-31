import numpy as np

import guard
import loader
import multimodel
import published
import rivals
import slide_series
from settings import PAPER, SECONDARY

PANCREAS, BREAST, LEAST = ("miR-125b-1-3p", "miR-4648", "miR-3201"), ("miR-23b-3p", "miR-92a-3p", "miR-191-5p"), 0.1


def signal(data, name):
    x = published.columns(data["values"], data["probes"], [f"hsa-{name}"])[:, 0]
    return np.where(np.isnan(x), np.nanmin(data["values"]), x)


def direction(result):
    low, high = result["interval"]
    clear = abs(result["auc"] - 0.5) >= LEAST and not low <= 0.5 <= high
    return int(np.sign(result["auc"] - 0.5)) if clear else 0


def in_both(first, second):
    return direction(first) != 0 and direction(first) == direction(second)


def separated(data, names, comparisons):
    return {n: {k: multimodel.auc(signal(data, n)[ill], signal(data, n)[well]) for k, (ill, well) in comparisons.items()} for n in names}


def pancreas(warm):
    cold = rivals.load("GSE59856")
    ill, well, series = cold["label"] == "pancreatic cancer", cold["label"] == "healthy control", np.array([c[:5] for c in slide_series.chips_from_files("GSE59856", cold["gsm"])])
    parts = {f"series {s}": (ill & (series == s), well & (series == s)) for s in np.unique(series)}
    inside = {k: p for k, p in parts.items() if min(p[0].sum(), p[1].sum()) >= slide_series.SMALLEST}
    far = separated(cold, PANCREAS, {"GSE59856, volunteers, -80 C": (ill, well), **inside})
    return joined(far, near(warm, "pancreatic cancer", PANCREAS))


def near(warm, kind, names):
    ill = warm["label"] == kind
    return separated(warm, names, {"GSE211692, benign patients, -20 C": (ill, rivals.benign_of(warm)), "GSE211692, outside controls": (ill, warm["group"] == "outside")})


def breast(warm):
    old, names = rivals.load("GSE73002"), multimodel.titles("GSE73002")
    title = np.array([names[g][:4] for g in old["gsm"]])
    far = separated(old, BREAST, {"GSE73002, people without cancer, -80 C": (title == "TR_B", old["label"] == "non-cancer"), "GSE73002, benign breast disease, -20 C": (title == "TS_B", title == "TS_G")})
    return joined(far, near(warm, "breast cancer", BREAST))


def joined(far, close):
    return {n: far[n] | close[n] for n in far}


def main():
    loader.require_lock("published_transfers", PAPER)
    warm = rivals.warm_data()
    result = {"pancreatic model": pancreas(warm), "breast panel": breast(warm)}
    both = {n: in_both(r[next(iter(r))], r["GSE211692, benign patients, -20 C"]) for group in result.values() for n, r in group.items()}
    guard.write_json(SECONDARY / "published-transfers.json", {**result, "same direction in both routes": both})


if __name__ == "__main__":
    main()
