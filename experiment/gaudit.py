import re

import numpy as np
from joblib import Parallel, delayed
from sklearn.metrics import adjusted_mutual_info_score, balanced_accuracy_score
from sklearn.model_selection import StratifiedGroupKFold
from threadpoolctl import threadpool_limits

import guard
import loader
import secondary
import storage
import training
from settings import PAPER, SECONDARY

FOLDS, DRAWS, SMALLEST_BAND, WORKERS = 5, 500, 25, 6


def age_band(age):
    return np.where(np.isnan(age), -1, np.nan_to_num(age) // 5).astype(int)


def folds(attribute, slides):
    count = min(FOLDS, *(len(np.unique(slides[attribute == v])) for v in np.unique(attribute)))
    return list(StratifiedGroupKFold(count, shuffle=True, random_state=0).split(attribute, attribute, slides))


def basic_interval(value, drawn):
    low, high = np.quantile(drawn, [0.025, 0.975])
    return [float(2 * value - high), float(2 * value - low)]


def information(a, b):
    value, rng = adjusted_mutual_info_score(a, b), np.random.default_rng(0)
    rows = (rng.integers(len(a), size=len(a)) for _ in range(DRAWS))
    return {"adjusted_mutual_information": float(value), "interval": basic_interval(value, [adjusted_mutual_info_score(a[r], b[r]) for r in rows])}


def detectability(x, attribute, slides):
    if len(np.unique(attribute)) < 2:
        return None
    predicted, parts = np.empty_like(attribute), folds(attribute, slides)
    with threadpool_limits(1):
        for train, test in parts:
            predicted[test] = training.primary().fit(x[train], attribute[train]).predict(x[test])
    return {**information(attribute, predicted), "balanced_accuracy": float(balanced_accuracy_score(attribute, predicted)),
            "samples": len(attribute), "values": len(np.unique(attribute)), "folds": len(parts)}


def usable(attribute):
    values, counts = np.unique(attribute, return_counts=True)
    return np.isin(attribute, values[(counts >= SMALLEST_BAND) & (values >= 0)])


def main_dataset():
    x, groups, slides, chips, _ = training.eligible()
    cancer = groups == "cancer"
    age, male = secondary.recorded_age_and_sex(chips).T
    attributes = {"storage route": (cancer | (groups != "outside")).astype(int), "sex": male.astype(int), "age": age_band(age)}
    jobs = [(name, label) for name in attributes for label in ("utility", "cancer", "cancer_free")]

    def one(name, label):
        a = attributes[name]
        if label == "utility":
            known = a >= 0
            return information(a[known], cancer[known].astype(int))
        rows = np.flatnonzero(cancer if label == "cancer" else ~cancer)
        rows = rows[usable(a[rows])]
        return detectability(x[rows], a[rows], slides[rows])

    done = Parallel(WORKERS)(delayed(one)(*job) for job in jobs)
    return {name: {label: r for (n, label), r in zip(jobs, done) if n == name} for name in attributes}


def one_hospital():
    gsm, _, values = loader.load("GSE73002")
    fields = storage.metadata("GSE73002")
    group = np.array([storage.group_of(fields[g][0]) for g in gsm])
    month = np.array([storage.month_of(fields[g][2]) for g in gsm])
    slide = np.array([m[1] if (m := re.search(r"(SH[0-9A-Z]{5})_Cell\d+", fields[g][2])) else g for g in gsm])
    breast = np.isin(group, [storage.GROUPS["TS_B"], storage.GROUPS["TR_B"]])

    def one(chosen):
        x = np.asarray(values)[chosen]
        return detectability(x[:, ~np.isnan(x).any(0)], (group[chosen] == storage.GROUPS["TR_B"]).astype(int), slide[chosen])

    return {"all breast cancers": one(breast), "May 2015": one(breast & (month == storage.MONTH))}


if __name__ == "__main__":
    loader.require_lock("gaudit", PAPER)
    result = {"GSE211692": main_dataset(), "GSE73002": one_hospital()}
    guard.write_json(SECONDARY / "gaudit.json", result)
    for part, table in result.items():
        for name, value in table.items():
            print(part, name, value, flush=True)
