import sys
from typing import NamedTuple

import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

import audit
import guard
import linking
import loader
import metrics
from settings import (ARMS, HELD_OUT, PAPER, PRIMARY_C, PRIMARY_MAX_ITER, PRIMARY_THREADS, SECONDARY, SEEDS, TEST_CANCERS, TEST_OUTSIDE,
                      TRAIN_CANCERS, TRAIN_CONTROLS, UNITS)

PROGRESS = PAPER / "progress.jsonl"
GSE211692_BENIGN = {"benign disease in the prostate": "prostate", "benign disease in the bone and soft tissue": "bone_soft_tissue",
                    "benign disease in the breast": "breast_ovary", "benign disease in the ovary": "breast_ovary"}


class Split(NamedTuple):
    train_cancers: np.ndarray
    hospital_controls: np.ndarray
    outside_controls: np.ndarray
    test_cancers: np.ndarray
    test_controls: np.ndarray
    test_outside: np.ndarray


def build_split(groups, slides, held_out, seed):
    rng = np.random.default_rng([seed, HELD_OUT.index(held_out) if held_out else len(HELD_OUT)])

    def draw(mask, size, forbidden):
        return rng.choice(np.flatnonzero(mask & ~np.isin(slides, forbidden)), size, replace=False)

    test_controls = np.flatnonzero(groups == held_out)
    held_slides = np.unique(slides[test_controls])
    others = np.isin(groups, [t for t in HELD_OUT if t != held_out])
    hospital = draw(others, TRAIN_CONTROLS, held_slides)
    outside = draw(groups == "outside", TRAIN_CONTROLS, held_slides)
    cancers = draw(groups == "cancer", TRAIN_CANCERS, held_slides)
    used = np.unique(slides[np.concatenate([hospital, outside, cancers])])
    return Split(cancers, hospital, outside, draw(groups == "cancer", TEST_CANCERS, used), test_controls,
                 draw(groups == "outside", TEST_OUTSIDE, used))


def arm_controls(split, share):
    from_hospital = round(TRAIN_CONTROLS * share)
    return np.concatenate([split.hospital_controls[:from_hospital], split.outside_controls[:TRAIN_CONTROLS - from_hospital]])


def primary():
    return make_pipeline(StandardScaler(), LogisticRegression(alpha=1 / PRIMARY_C, class_weight="balanced", max_iter=PRIMARY_MAX_ITER))


def fit_primary(x, cancer, _from_hospital):
    return primary().fit(x, cancer)


def run_split(x, groups, slides, share, held_out, seed, fit):
    split = build_split(groups, slides, held_out, seed)
    controls = arm_controls(split, share)
    rows = np.concatenate([split.train_cancers, controls])
    cancer = np.arange(len(rows)) < TRAIN_CANCERS
    model = fit(x[rows], cancer, ~cancer & (groups[rows] != "outside"))
    scores = {f"{name}_scores": model.predict_proba(x[getattr(split, name)])[:, 1] for name in ("test_cancers", "test_controls", "test_outside")}
    arrays = {**{name: getattr(split, name) for name in ("train_cancers", "test_cancers", "test_controls", "test_outside")},
              "train_controls": controls, **scores}
    return metrics.evaluate(*(scores[f"{n}_scores"] for n in ("test_cancers", "test_controls", "test_outside"))), arrays


def _group(record, row):
    if row["exclusion"] or record.status == "mixed":
        return ""
    if record.status == "cancer":
        return "" if row["hospital"] != "unknown" else "cancer"
    if record.label in GSE211692_BENIGN:
        return GSE211692_BENIGN[record.label] if row["hospital"] == audit.HOSPITAL_NAME else ""
    return "outside" if row["hospital"] in audit.OUTSIDE else ""


def eligible():
    gsm, probes, values = loader.load("GSE211692")
    rows = {r["chip"]: r for r in linking.read_map() if r["chip"]}
    records = audit.reproduction.records_of("GSE211692")
    groups = np.array([_group(records[g], rows[records[g].chip]) for g in gsm])
    chips = np.array([records[g].chip for g in gsm])
    keep = groups != ""
    return np.asarray(values)[keep], groups[keep], np.array([c.split("_")[0] for c in chips[keep]]), chips[keep], probes


def unit_name(algorithm, arm, held_out, seed):
    return f"{algorithm}__{arm}__{held_out}__s{seed:02d}"


def with_chips(result, chips):
    values, arrays = result
    return values, {k: v if k.endswith("_scores") else chips[v] for k, v in arrays.items()}


def outcomes(name):
    with np.load(UNITS / f"{name}.npz") as z:
        return {"cancers": dict(zip(z["test_cancers"].tolist(), (z["test_cancers_scores"] >= 0.5).tolist())),
                "controls": dict(zip(z["test_controls"].tolist(), (z["test_controls_scores"] < 0.5).tolist()))}


def bootstrap_intervals(algorithm="logistic"):
    pairs = {h: [[outcomes(unit_name(algorithm, arm, h, s)) for s in SEEDS] for arm in ("mixed_controls", "outside_only")] for h in HELD_OUT}
    return {h: metrics.paired_bootstrap(*runs) for h, runs in pairs.items()}


def check_splits(groups, slides):
    for held in HELD_OUT:
        for seed in SEEDS:
            s = build_split(groups, slides, held, seed)
            trained = np.concatenate([s.train_cancers, s.hospital_controls, s.outside_controls])
            tested = np.concatenate([s.test_cancers, s.test_controls, s.test_outside])
            assert not set(slides[trained]) & set(slides[tested]) and held not in set(groups[trained])
            assert [len(set(p.tolist())) for p in s] == [1000, 280, 280, 2000, int((groups == held).sum()), 1000]
    print("splits checked", len(HELD_OUT) * len(SEEDS))


if __name__ == "__main__":
    x, groups, slides, chips, _ = eligible()
    if sys.argv[1] == "check":
        print({g: int((groups == g).sum()) for g in np.unique(groups)})
        check_splits(groups, slides)
    elif sys.argv[1] == "bootstrap":
        guard.write_json(SECONDARY / "bootstrap.json", bootstrap_intervals())
    else:
        plan = {unit_name("logistic", arm, held, seed): (ARMS[arm], held, seed) for seed in SEEDS for held in HELD_OUT for arm in ARMS}
        with threadpool_limits(PRIMARY_THREADS):
            guard.run_batch(list(plan), lambda n: with_chips(run_split(x, groups, slides, *plan[n], fit_primary), chips), UNITS, PROGRESS)
