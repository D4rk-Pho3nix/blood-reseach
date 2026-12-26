import numpy as np

import guard
import linking
import published
import secondary
import training
from settings import ARMS, HELD_OUT, SECONDARY, SEEDS, UNITS

NUMBER = 4
MEASURES = ("sensitivity", "specificity", "balanced_accuracy")
NOTE = "miRBiT was trained on all of GSE211692, so on every test sample used here; this comparison favours miRBiT"


def rank(separation):
    return np.argsort(-separation.min(1), kind="stable")


def distinct_pairs(ranked, number):
    chosen, used = [], set()
    for a, b in ranked:
        if len(chosen) < number and not {a, b} & used:
            chosen.append((a, b))
            used |= {a, b}
    return chosen


def _share_above(x):
    return np.mean([row[:, None] > row[None, :] for row in x], axis=0)


def fit(x, source):
    columns = secondary.top_mirnas(x)
    share = {s: _share_above(x[source == s][:, columns]) for s in np.unique(source)}
    separation = np.stack([(share["cancer"] - v).ravel() for s, v in share.items() if s != "cancer"], axis=1)
    ranked = (divmod(int(i), len(columns)) for i in rank(separation))
    return [(int(columns[a]), int(columns[b])) for a, b in distinct_pairs(ranked, NUMBER)]


def call(x, chosen):
    votes = np.stack([x[:, a] > x[:, b] for a, b in chosen], axis=1)
    return (2 * votes.sum(1) > len(chosen)) | ((2 * votes.sum(1) == len(chosen)) & votes[:, 0])


def measures(cancers, controls):
    sensitivity, specificity = float(cancers.mean()), float(1 - controls.mean())
    return {"sensitivity": sensitivity, "specificity": specificity, "balanced_accuracy": (sensitivity + specificity) / 2}


def sources(groups, chips):
    hospital = {r["chip"]: r["hospital"] for r in linking.read_map() if r["chip"]}
    return np.array([hospital[c] if g == "outside" else g for g, c in zip(groups, chips)])


def run_unit(x, groups, slides, source, probes, held, seed):
    split = training.build_split(groups, slides, held, seed)
    rows = np.concatenate([split.train_cancers, training.arm_controls(split, ARMS["mixed_controls"])])
    chosen = fit(x[rows], source[rows])
    tests = [split.test_cancers, split.test_controls, split.test_outside]
    own = [call(x[t], chosen) for t in tests]
    mirbit = [published.mirbit(published.columns(x[t], probes, published.MIRBIT_NAMES)) for t in tests]
    names = {v: k for k, v in published.loader.probe_ids_by_name().items()}
    return {"pairs": [[names[probes[i]] for i in pair] for pair in chosen],
            **{name: {**measures(c[0], c[1]), "specificity_outside": float(1 - c[2].mean())} for name, c in (("pair_classifier", own), ("mirbit", mirbit))}}


def _mean(runs, model):
    return {m: {"mean": float(np.mean([r[model][m] for r in runs])), "sd": float(np.std([r[model][m] for r in runs], ddof=1))} for m in (*MEASURES, "specificity_outside")}


if __name__ == "__main__":
    x, groups, slides, chips, probes = training.eligible()
    source = sources(groups, chips)
    plan = {training.unit_name("pairs", "mixed_controls", h, s): (h, s) for s in SEEDS for h in HELD_OUT}
    guard.run_batch(list(plan), lambda n: run_unit(x, groups, slides, source, probes, *plan[n]), UNITS, training.PROGRESS)
    result = {}
    for held in HELD_OUT:
        runs = [guard.read_json(UNITS / f"{training.unit_name('pairs', 'mixed_controls', held, s)}.json") for s in SEEDS]
        result[held] = {model: _mean(runs, model) for model in ("pair_classifier", "mirbit")}
    guard.write_json(SECONDARY / "pair-classifier.json", {"mark": "secondary", "note": NOTE, "held_out_types": result})
