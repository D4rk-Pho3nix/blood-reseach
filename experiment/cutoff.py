import sys

import numpy as np
from scipy.special import expit, logit
from threadpoolctl import threadpool_limits

import guard
import metrics
import pairs
import training
from settings import ARMS, HELD_OUT, PAPER, SECONDARY, SEEDS, TRAIN_CANCERS, UNITS

FOLD_THREADS = 4
TIE = 1e-12
CLIP = 1e-7


def log_odds(probability):
    return logit(np.clip(probability.astype(np.float64), CLIP, 1 - CLIP))


def _tied_runs(best):
    edges = np.flatnonzero(np.diff(np.r_[0, best.astype(int), 0]))
    return edges[::2], edges[1::2]


def learn(cancers, controls):
    steps = np.unique(np.concatenate([cancers, *controls.values()]))
    sensitivity = 1 - np.searchsorted(np.sort(cancers), steps[:-1], side="right") / len(cancers)
    specificity = np.min([np.searchsorted(np.sort(c), steps[:-1], side="right") / len(c) for c in controls.values()], axis=0)
    value = (sensitivity + specificity) / 2
    starts, ends = _tied_runs(value >= value.max() - TIE)
    widest = np.argmax(np.round(steps[ends] - steps[starts], 12))
    return float((steps[starts[widest]] + steps[ends[widest]]) / 2)


def out_of_group_scores(x, sites, slides, rng, fit):
    cancer = sites == "cancer"
    names = np.unique(sites[~cancer])
    cancer_slides = rng.permutation(np.unique(slides[cancer]))
    part = {s: i % len(names) for i, s in enumerate(cancer_slides)}
    fold = np.array([part[s] if c else int(np.flatnonzero(names == g)[0]) for s, c, g in zip(slides, cancer, sites)])
    scores = np.empty(len(x))
    for k in range(len(names)):
        left_out = fold == k
        kept = ~left_out & ~np.isin(slides, slides[left_out])
        scores[left_out] = log_odds(fit(x[kept], cancer[kept], None).predict_proba(x[left_out])[:, 1])
    return scores


def evaluate(arrays, cut):
    called = {n: log_odds(arrays[f"test_{n}_scores"]) >= cut for n in ("cancers", "controls", "outside")}
    sensitivity, specificity = float(called["cancers"].mean()), float(1 - called["controls"].mean())
    return {"balanced_accuracy": (sensitivity + specificity) / 2, "sensitivity": sensitivity, "specificity": specificity,
            "specificity_outside": float(1 - called["outside"].mean()), "missed_cancers": int((~called["cancers"]).sum()),
            "false_alarms": int(called["controls"].sum()), "cut": cut, "cut_probability": float(expit(cut))}


def saved(arm, held, seed):
    with np.load(UNITS / f"{training.unit_name('logistic', arm, held, seed)}.npz") as z:
        return {k: z[k] for k in z}


def run_unit(x, groups, sites, slides, chips, arm, held, seed):
    split = training.build_split(groups, slides, held, seed)
    rows = np.concatenate([split.train_cancers, training.arm_controls(split, ARMS[arm])])
    arrays = saved(arm, held, seed)
    if chips[rows].tolist() != [*arrays["train_cancers"], *arrays["train_controls"]]:
        raise ValueError(f"training samples differ from attempt 1: {arm} {held} {seed}")
    scores = out_of_group_scores(x[rows], sites[rows], slides[rows], np.random.default_rng([seed, HELD_OUT.index(held), 7]), training.fit_primary)
    names = sites[rows]
    cut = learn(scores[:TRAIN_CANCERS], {g: scores[names == g] for g in np.unique(names[TRAIN_CANCERS:])})
    return evaluate(arrays, cut)


def outcomes(arm, held, seed, cut=None):
    arrays = saved(arm, held, seed)
    level = guard.read_json(UNITS / f"{training.unit_name('cutoff', arm, held, seed)}.json")["cut"] if cut is None else cut
    return {"cancers": dict(zip(arrays["test_cancers"].tolist(), (log_odds(arrays["test_cancers_scores"]) >= level).tolist())),
            "controls": dict(zip(arrays["test_controls"].tolist(), (log_odds(arrays["test_controls_scores"]) < level).tolist()))}


def intervals():
    table = {}
    for held in HELD_OUT:
        mixed, outside, fixed = ([outcomes(arm, held, s, cut) for s in SEEDS] for arm, cut in
                                 (("mixed_controls", None), ("outside_only", None), ("mixed_controls", 0.0)))
        table[held] = {"mixed_minus_outside": metrics.paired_bootstrap(mixed, outside), "learned_minus_fixed_cut_in_mixed": metrics.paired_bootstrap(mixed, fixed)}
    return table


if __name__ == "__main__":
    if sys.argv[1] == "intervals":
        guard.write_json(SECONDARY / "retune-a-intervals.json", intervals())
    else:
        training.loader.require_lock("retune-a", PAPER)
        x, groups, slides, chips, _ = training.eligible()
        sites = pairs.sources(groups, chips)
        plan = {training.unit_name("cutoff", arm, held, seed): (arm, held, seed) for seed in SEEDS for held in HELD_OUT for arm in sys.argv[1:]}
        with threadpool_limits(FOLD_THREADS):
            guard.run_batch(list(plan), lambda n: run_unit(x, groups, sites, slides, chips, *plan[n]), UNITS, training.PROGRESS)
