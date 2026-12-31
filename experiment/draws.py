import numpy as np

import further_rules
import guard
import later_rules
import loader
import published
import rebuilt
import reproduction
import rivals
from settings import PAPER, SECONDARY

SEEDS = 200


def groups():
    warm, cold = rivals.warm_data(), rivals.load("GSE59856")
    built = further_rules.members(rebuilt.BUILT_FROM)
    unseen = np.array([c not in built for c in warm["chip"]])
    own = later_rules.cancer(warm) & (warm["label"] != rebuilt.UNDETECTED) & unseen
    return {"cancers, GSE59856": (cold, later_rules.cancer(cold)), "volunteers, GSE59856": (cold, cold["label"] == "healthy control"),
            "cancers, GSE211692": (warm, own), "benign patients": (warm, rivals.benign_of(warm)), "outside controls": (warm, warm["group"] == "outside")}


def spread(counts):
    return {"lowest": int(min(counts)), "median": float(np.median(counts)), "highest": int(max(counts))}


def main():
    loader.require_lock("draws", PAPER)
    lung, parts = reproduction.lung_set(), groups()
    inputs = {k: published.columns(d["values"][m], d["probes"], reproduction.RECONSTRUCTIONS["p804"]["mirnas"]).astype(np.float64) for k, (d, m) in parts.items()}
    complete = {k: x[~np.isnan(x).any(1)] for k, x in inputs.items()}
    rows = []
    for seed in range(SEEDS):
        model, record = reproduction.reproduce_p804(seed, lung)
        rows.append({"seed": seed, "entry": record["status"], **{k: int((rebuilt.index(model, x) >= 0).sum()) for k, x in complete.items()}})
    kept = [r for r in rows if r["entry"] == "passed"]
    guard.write_json(SECONDARY / "draws.json", {"totals": {k: len(x) for k, x in complete.items()}, "passed": len(kept), "draws": len(rows),
                                                "all draws": {k: spread([r[k] for r in rows]) for k in complete}, "draws that passed": {k: spread([r[k] for r in kept]) for k in complete}, "by seed": rows})


if __name__ == "__main__":
    main()
