import csv
import sys

import joblib
import numpy as np
from sklearn.ensemble import AdaBoostClassifier, GradientBoostingClassifier, RandomForestClassifier
from sklearn.linear_model import LassoCV
from sklearn.model_selection import StratifiedKFold, cross_val_predict, train_test_split
from sklearn.svm import SVC
from sklearn.tree import DecisionTreeClassifier

import guard
import linking
import loader
import published
from settings import DATA, DEVELOPMENT_SETS, OPENED_SETS, PAPER, RECONSTRUCTIONS, SECONDARY, SURGERY, VERIFICATION

WRONG_CALLS = {"GSE112264": 242, "GSE122497": 340, "GSE137140": 216, "GSE164174": 488}
MODELS = DATA / "models"
PROGRESS = PAPER / "progress.jsonl"


def list_labels(name):
    with open(VERIFICATION / f"data/mirbit-lists/{name}", newline="") as f:
        return {row[0]: row[1] for row in list(csv.reader(f))[1:]}


def records_of(series):
    return {r.gsm: r for r in linking.read_records(VERIFICATION / f"data/geo-metadata/{series}.json")}


def hospital_by_chip():
    return {r["chip"]: r["hospital"] for r in linking.read_map() if r["chip"]}


def reproduce_mirbit():
    own = {}
    for series in OPENED_SETS:
        gsm, probes, values = loader.load(series)
        truth = list_labels(f"{series}_metadatah.csv")
        called = published.mirbit(published.columns(values, probes, published.MIRBIT_NAMES))
        own[series] = int(sum(c != (truth[g] == "cancer") for g, c in zip(gsm, called)))
    return {"name": "miRBiT", "published": {"wrong_calls": WRONG_CALLS}, "own": {"wrong_calls": own},
            "difference": {"wrong_calls": {s: own[s] - WRONG_CALLS[s] for s in own}},
            "status": "passed" if own == WRONG_CALLS else "failed"}


def lung_set():
    gsm, probes, values = loader.load("GSE137140")
    records, hospital = records_of("GSE137140"), hospital_by_chip()
    keep = [i for i, g in enumerate(gsm) if records[g].label != SURGERY]
    chips = [records[gsm[i]].chip for i in keep]
    cancer = np.array([records[gsm[i]].status == "cancer" for i in keep])
    return chips, cancer, np.array([hospital[c] for c in chips]), np.asarray(values)[keep], probes


def reproduce_lung():
    _, cancer, _, values, probes = lung_set()
    called = published.lung_call(published.lung_index(published.columns(values, probes, published.LUNG_WEIGHTS)))
    return published.record("2020 lung model (p793)", (0.950, 0.990), published.rates(called, cancer))


def t_statistics(x, cancer):
    a, b = x[cancer].astype(np.float64), x[~cancer].astype(np.float64)
    pooled = (a.var(0, ddof=1) * (len(a) - 1) + b.var(0, ddof=1) * (len(b) - 1)) / (len(a) + len(b) - 2)
    return (a.mean(0) - b.mean(0)) / np.sqrt(pooled * (1 / len(a) + 1 / len(b)))


def reproduce_p804(seed=None, data=None):
    spec = RECONSTRUCTIONS["p804"]
    chips, cancer, hospital, values, probes = data or lung_set()
    x = published.columns(values, probes, spec["mirnas"])
    rng = np.random.default_rng(spec["seed"] if seed is None else seed)
    pools = ((cancer, spec["cancers"]), (~cancer & (hospital == "cancer hospital"), spec["controls_per_hospital"]),
             (~cancer & (hospital == "Yokohama"), spec["controls_per_hospital"]))
    draw = np.concatenate([rng.choice(np.flatnonzero(mask), n, replace=False) for mask, n in pools])
    weights = t_statistics(x[draw], cancer[draw])
    total = x[draw] @ weights
    model = {"mirnas": spec["mirnas"], "weights": weights, "low": total.min(), "high": total.max(), "cut": spec["cut"],
             "training_chips": [chips[i] for i in draw]}
    rest = np.setdiff1d(np.arange(len(chips)), draw)
    return model, published.reconstruction_record("p804", (0.99, 0.99), published.rates(p804_call(model, x[rest]), cancer[rest]))


def p804_call(model, x):
    index = 10 * (x @ model["weights"] - model["low"]) / (model["high"] - model["low"])
    return index >= model["cut"]


def _shrunk(z, sizes):
    mean, var = z.mean(0), z.var(0, ddof=1)
    prior_mean, prior_var = mean.mean(), mean.var(ddof=1)
    m, s2 = var.mean(), var.var(ddof=1)
    shape, rate = (2 * s2 + m * m) / s2, (m * s2 + m ** 3) / s2
    shift, scale = mean, var
    for _ in range(100):
        new_shift = (sizes * prior_var * mean + scale * prior_mean) / (sizes * prior_var + scale)
        new_scale = (rate + 0.5 * ((z - new_shift) ** 2).sum(0)) / (sizes / 2 + shape - 1)
        done = max(np.abs(new_shift - shift).max(), np.abs(new_scale - scale).max()) < 1e-4
        shift, scale = new_shift, new_scale
        if done:
            break
    return shift, scale


def combat(values, batch):
    batches = {b: np.flatnonzero(batch == b) for b in dict.fromkeys(batch)}
    means = {b: values[i].mean(0) for b, i in batches.items()}
    centre = sum(len(i) * means[b] for b, i in batches.items()) / len(values)
    spread = np.sqrt(sum(((values[i] - means[b]) ** 2).sum(0) for b, i in batches.items()) / len(values))
    reference = {"centre": centre, "spread": np.where(spread > 0, spread, 1)}
    out = np.empty_like(values)
    for i in batches.values():
        out[i] = combat_new_batch(reference, values[i])
    return out, reference


def combat_new_batch(reference, values):
    z = (values - reference["centre"]) / reference["spread"]
    shift, scale = _shrunk(z, len(z))
    return ((z - shift) / np.sqrt(scale) * reference["spread"] + reference["centre"]).astype(np.float32)


def filled(values):
    x = np.array(values, dtype=np.float32)
    counts = (~np.isnan(x)).sum(0)
    means = np.where(counts > 0, np.nansum(x, axis=0) / np.maximum(counts, 1), np.nan)
    return np.where(np.isnan(x), means, x)


def development_table():
    rows = {r["chip"]: r for r in linking.read_map() if r["chip"]}
    parts, seen = [], set()
    probes = loader.load("GSE124158-GPL21263")[1]
    for series in DEVELOPMENT_SETS:
        gsm, names, values = loader.load(series)
        records, where = records_of(series), {p: i for i, p in enumerate(names)}
        keep = [i for i, g in enumerate(gsm) if records[g].chip not in seen and records[g].label != SURGERY
                and not rows[records[g].chip]["exclusion"] and rows[records[g].chip]["status"] in ("cancer", "cancer-free")]
        seen |= {records[gsm[i]].chip for i in keep}
        if keep:
            x = filled(np.asarray(values)[:, [where[p] for p in probes]])[keep]
            parts.append((series, [records[gsm[i]].chip for i in keep], [records[gsm[i]].status == "cancer" for i in keep], x))
    x = np.concatenate([p[3] for p in parts])
    x = np.where(np.isnan(x), np.nanmean(x, axis=0), x)
    chips = [c for p in parts for c in p[1]]
    return chips, np.array([s for p in parts for s in p[2]]), np.array([p[0] for p in parts for _ in p[1]]), x, probes


def selected_mirnas(x, y, spec):
    lasso = LassoCV(cv=StratifiedKFold(spec["lasso_folds"], shuffle=True, random_state=spec["seed"]).split(x, y),
                    alphas=spec["lasso_alphas"], n_jobs=4, precompute=True).fit(x, y)
    left = np.arange(x.shape[1])
    while len(left) > spec["rfe_keep"]:
        forest = RandomForestClassifier(spec["rfe_trees"], n_jobs=10, random_state=spec["seed"]).fit(x[:, left], y)
        size = max(spec["rfe_keep"], int(len(left) * (1 - spec["rfe_step"])))
        left = left[np.sort(np.argsort(-forest.feature_importances_, kind="stable")[:size])]
    kept = np.flatnonzero(lasso.coef_)
    print("LASSO kept", len(kept), "elimination kept", len(left), flush=True)
    return np.intersect1d(kept, left)


def fit_p008():
    spec = RECONSTRUCTIONS["p008"]
    chips, cancer, batch, x, probes = development_table()
    print("development samples", len(chips), "cancer", int(cancer.sum()), flush=True)
    x, reference = combat(x, batch)
    train, test = train_test_split(np.arange(len(chips)), test_size=0.5, stratify=cancer, random_state=spec["seed"])
    mean, sd = x[train].mean(0), x[train].std(0, ddof=1)
    sd = np.where(sd > 0, sd, 1)
    z = (x - mean) / sd
    kept = selected_mirnas(z[train], cancer[train], spec)
    print("shared microRNAs", len(kept), flush=True)
    svm = SVC(C=spec["svm_c"], gamma="scale")
    ada = AdaBoostClassifier(DecisionTreeClassifier(max_depth=spec["ada_depth"], random_state=spec["seed"]),
                             n_estimators=spec["ada_rounds"], random_state=spec["seed"])
    folds = StratifiedKFold(spec["stack_folds"], shuffle=True, random_state=spec["seed"])
    inputs = np.column_stack([cross_val_predict(m, z[train][:, kept], cancer[train], cv=folds, method="decision_function", n_jobs=5) for m in (svm, ada)])
    model = {"probes": probes, "reference": reference, "mean": mean, "sd": sd, "kept": kept, "cut": spec["cut"],
             "svm": svm.fit(z[train][:, kept], cancer[train]), "ada": ada.fit(z[train][:, kept], cancer[train]),
             "stack": GradientBoostingClassifier(n_estimators=spec["gbm_trees"], max_depth=spec["gbm_depth"], random_state=spec["seed"]).fit(inputs, cancer[train]),
             "training_chips": [chips[i] for i in train], "development_chips": chips}
    own = p008_call(model, x[test])
    print("internal test half", published.rates(own, cancer[test]), flush=True)
    return model


def p008_call(model, corrected):
    z = ((corrected - model["mean"]) / model["sd"])[:, model["kept"]]
    inputs = np.column_stack([model[m].decision_function(z) for m in ("svm", "ada")])
    return model["stack"].predict_proba(inputs)[:, 1] >= model["cut"]


def p008_external(model):
    gsm, probes, values = loader.load("GSE211692")
    where = {p: i for i, p in enumerate(probes)}
    x = combat_new_batch(model["reference"], np.asarray(values)[:, [where[p] for p in model["probes"]]])
    return gsm, p008_call(model, x)


def reproduce_p008():
    MODELS.mkdir(parents=True, exist_ok=True)
    path = MODELS / "p008.joblib"
    if not path.exists():
        joblib.dump(fit_p008(), path)
    gsm, called = p008_external(joblib.load(path))
    truth = list_labels("meta_train_full.csv")
    cancer = np.array([truth[g] == "cancer" for g in gsm])
    return published.reconstruction_record("p008", (0.9451, 0.9949), published.rates(called, cancer))


def run(name):
    if name == "p804":
        model, result = reproduce_p804()
        MODELS.mkdir(parents=True, exist_ok=True)
        joblib.dump(model, MODELS / "p804.joblib")
        return result
    return {"mirbit": reproduce_mirbit, "lung": reproduce_lung, "p008": reproduce_p008}[name]()


if __name__ == "__main__":
    names = sys.argv[1:] or ["mirbit", "lung", "p804", "p008"]
    guard.run_batch(names, run, SECONDARY / "reproduction", PROGRESS)
    parts = {n: guard.read_json(SECONDARY / f"reproduction/{n}.json") for n in ("mirbit", "lung", "p804", "p008") if (SECONDARY / f"reproduction/{n}.json").exists()}
    guard.write_json(SECONDARY / "reproduction.json", parts)
    for n, p in parts.items():
        print(n, p["status"], p["own"])
