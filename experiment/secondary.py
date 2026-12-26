import json
import re
import sys
from functools import partial

import numpy as np
from scipy.special import expit
from sklearn.ensemble import HistGradientBoostingClassifier, RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

import guard
import metrics
import preprocessing
import training
from settings import (ARMS, CONTROL_SHARES, DRO_GROUP_STEP, DRO_ITERATIONS, DRO_STEP, FOREST_TREES, HELD_OUT, MIN_MEAN_LOG2,
                      PRIMARY_C, SECONDARY, SECONDARY_THREADS, SEEDS, SHUFFLE_RANGE, THREADS, TOP_MIRNAS, UNITS, VERIFICATION)

ONE_SOURCE = {"status": "not applicable", "reason": "CORAL needs two control sources; the controls of this arm come from one source only"}


class Scaled:
    def __init__(self, scaler, model):
        self.scaler, self.model = scaler, model

    def predict_proba(self, x):
        return self.model.predict_proba(self.scaler.transform(x))


class OnColumns:
    def __init__(self, columns, model):
        self.columns, self.model = columns, model

    def predict_proba(self, x):
        return self.model.predict_proba(x[:, self.columns])


class GroupDRO:
    def fit(self, x, cancer, from_hospital):
        self.scaler = StandardScaler().fit(x)
        z = np.column_stack([self.scaler.transform(x), np.ones(len(x))]).astype(np.float64)
        sign = np.where(cancer, 1.0, -1.0)
        groups = [g for g in (cancer, ~cancer & ~from_hospital, from_hospital) if g.any()]
        member = np.stack([g / g.sum() for g in groups])
        self.weights, share = np.zeros(z.shape[1]), np.full(len(groups), 1 / len(groups))
        penalty = np.r_[np.full(z.shape[1] - 1, 1 / (PRIMARY_C * len(x))), 0.0]
        for _ in range(DRO_ITERATIONS):
            margin = sign * (z @ self.weights)
            share = share * np.exp(DRO_GROUP_STEP * (member @ np.logaddexp(0, -margin)))
            share /= share.sum()
            slope = -(share @ member) * sign * expit(-margin)
            self.weights -= DRO_STEP * (z.T @ slope + penalty * self.weights)
        return self

    def predict_proba(self, x):
        p = expit(self.scaler.transform(x) @ self.weights[:-1] + self.weights[-1])
        return np.column_stack([1 - p, p])


def _covariance_power(x, power, y):
    u, s, _ = np.linalg.svd((x - x.mean(0)).T / np.sqrt(len(x) - 1), full_matrices=False)
    return y + (y @ u) * ((1 + s ** 2) ** power - 1) @ u.T


def aligned(outside, hospital):
    centre = outside.mean(0)
    white = _covariance_power(outside, -0.5, outside - centre)
    return _covariance_power(hospital, 0.5, white) + centre


def top_mirnas(x):
    expressed = np.flatnonzero(x.mean(0) > MIN_MEAN_LOG2)
    order = np.argsort(-np.median(x[:, expressed], axis=0), kind="stable")
    return np.sort(expressed[order[:TOP_MIRNAS]])


def fit_coral(x, cancer, from_hospital):
    scaler = StandardScaler().fit(x)
    z = scaler.transform(x).astype(np.float64)
    outside = ~cancer & ~from_hospital
    z[outside] = aligned(z[outside], z[from_hospital])
    return Scaled(scaler, training.primary().fit(z, cancer))


def fit_top(x, cancer, from_hospital):
    columns = top_mirnas(x)
    return OnColumns(columns, training.fit_primary(x[:, columns], cancer, from_hospital))


def fit_filter_rank(x, cancer, from_hospital):
    columns = top_mirnas(x)
    return preprocessing.fit_transformed(lambda rows: preprocessing.within_sample_ranks(rows[:, columns]), x, cancer, from_hospital)


def fit_shuffled(x, cancer, from_hospital, seed):
    return training.fit_primary(x, np.random.default_rng([seed, 99]).permutation(cancer), from_hospital)


FITS = {
    "forest": lambda seed: lambda x, y, _: RandomForestClassifier(FOREST_TREES, class_weight="balanced", n_jobs=THREADS, random_state=seed).fit(x, y),
    "boosting": lambda seed: lambda x, y, _: HistGradientBoostingClassifier(class_weight="balanced", random_state=seed).fit(x, y),
    "coral": lambda seed: fit_coral,
    "groupdro": lambda seed: GroupDRO().fit,
    "top211": lambda seed: fit_top,
    "agesex": lambda seed: training.fit_primary,
    "shuffled": lambda seed: partial(fit_shuffled, seed=seed),
    "rank": lambda seed: partial(preprocessing.fit_transformed, preprocessing.within_sample_ranks),
    "quantile": lambda seed: lambda x, y, h: preprocessing.fit_transformed(preprocessing.quantile_map(x), x, y, h),
    "filter_rank": lambda seed: fit_filter_rank,
    "logistic": lambda seed: training.fit_primary,
}


def run(algorithm, x, groups, slides, share, held_out, seed):
    if algorithm == "coral" and share in (0.0, 1.0):
        return dict(ONE_SOURCE)
    return training.run_split(x, groups, slides, share, held_out, seed, FITS[algorithm](seed))


def shuffle_gate(means):
    low, high = SHUFFLE_RANGE
    return sorted(h for h, m in means.items() if not low <= m <= high)


def recorded_age_and_sex(chips):
    rows = json.loads((VERIFICATION / "data/geo-metadata/GSE211692.json").read_text())
    fields = {}
    for _, values in rows:
        for i, value in enumerate(values):
            if match := re.match(r"(sex|age): *(.+)", value, re.I):
                fields.setdefault(i, {})[match[1].lower()] = match[2]
    codes = next(v for k, v in rows if k == "!Sample_supplementary_file")
    chip = [training.linking.CHIP.search(c)[0] for c in codes]
    table = {c: (float(f["age"]) if re.fullmatch(r"[\d.]+", f["age"]) else np.nan, float(f["sex"] == "Male")) for c, f in ((chip[i], f) for i, f in fields.items())}
    return np.array([table[c] for c in chips])


def age_and_sex(chips):
    x = recorded_age_and_sex(chips)
    print("ages missing", int(np.isnan(x[:, 0]).sum()), flush=True)
    x[np.isnan(x[:, 0]), 0] = np.nanmedian(x[:, 0])
    return x


def plan(algorithm):
    if algorithm == "share":
        arms = {f"share{round(100 * s)}": s for s in CONTROL_SHARES if s != ARMS["mixed_controls"]}
        return {training.unit_name("logistic", a, h, s): ("logistic", share, h, s) for s in SEEDS for h in HELD_OUT for a, share in arms.items()}
    return {training.unit_name(algorithm, a, h, s): (algorithm, share, h, s) for s in SEEDS for h in HELD_OUT for a, share in ARMS.items()}


def summary(algorithm):
    table = {}
    for name in plan(algorithm):
        kind, arm, held, _ = name.split("__")
        table.setdefault(arm, {}).setdefault(held, []).append(guard.read_json(UNITS / f"{name}.json"))
    return {arm: {held: _means(runs) for held, runs in by_type.items()} for arm, by_type in table.items()}


def _means(runs):
    if "status" in runs[0]:
        return runs[0]
    values = {m: [r[m] for r in runs if r[m] is not None] for m in metrics.NAMES}
    return {m: {"mean": float(np.mean(v)), "sd": float(np.std(v, ddof=1)), "seeds": len(v)} if len(v) > 1 else None for m, v in values.items()}


if __name__ == "__main__":
    x, groups, slides, chips, _ = training.eligible()
    for algorithm in sys.argv[1:]:
        data = age_and_sex(chips) if algorithm == "agesex" else x
        units = plan(algorithm)

        def unit(name):
            result = run(units[name][0], data, groups, slides, *units[name][1:])
            return result if isinstance(result, dict) else training.with_chips(result, chips)

        with threadpool_limits(SECONDARY_THREADS):
            finished = guard.run_batch(list(units), unit, UNITS, training.PROGRESS)
        if not finished:
            sys.exit("stopped at the memory limit")
        table = summary(algorithm)
        guard.write_json(SECONDARY / f"{algorithm}.json", {"note": "secondary: no effect on the verdict", "arms": table})
        if algorithm == "shuffled":
            wrong = {arm: shuffle_gate({h: r["balanced_accuracy"]["mean"] for h, r in t.items()}) for arm, t in table.items()}
            print("shuffled means outside the range", wrong, flush=True)
            if any(wrong.values()):
                sys.exit("leakage check needed")
