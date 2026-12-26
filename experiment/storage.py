import re
import sys
from pathlib import Path

import joblib
import numpy as np
from scipy.stats import mannwhitneyu, rankdata

import audit
import guard
import loader
import published
import reproduction
from settings import SECONDARY, VERIFICATION

GROUPS = {"TS_B": "breast_cancer_minus20", "TR_B": "breast_cancer_minus80", "TS_G": "benign_breast_minus20", "TR_PR": "prostate_disease_minus80"}
MONTH = "201505"
CHECK_SETS = ("GSE211692", "GSE106817")


def group_of(title):
    return GROUPS.get(title.split(":")[0], "")


def month_of(address):
    found = re.search(r"_(20\d{4})\d{2}_", address)
    return found[1] if found else ""


def primary_mark(comparisons):
    warm = [audit.exact_interval(*w) for w, _ in comparisons]
    cold = [audit.exact_interval(*c) for _, c in comparisons]
    if cold[0][0] > 0.5:
        return "contradicted"
    return "supported" if all(low > 0.5 for low, _ in warm) and all(high < 0.5 for _, high in cold) else "inconclusive"


def second_mark(low, high):
    return "storage does not explain miRBiT in general" if low > 0.5 else "supported in a second campus" if high < 0.5 else "inconclusive"


def metadata(series):
    path = next(Path(VERIFICATION / "data").glob(f"*/{series}.json"))
    rows = guard.read_json(path)
    field = lambda key, start="": next(v for k, v in rows if key in k and v[0].startswith(start))
    return dict(zip(field("geo_accession"), zip(field("title"), field("characteristics", "dis" if series == "GSE59856" else "diagnosis"), field("supplementary_file"))))


def agreement(gsm, probes, values, chip):
    own = {chip[g]: i for i, g in enumerate(gsm)}
    result = {}
    for other in CHECK_SETS:
        records, names, theirs = loader.load(other)
        labels = reproduction.records_of(other)
        codes = [labels[g].chip for g in records]
        shared = [(own[c], i) for i, c in enumerate(codes) if c in own]
        here, there = ({p: i for i, p in enumerate(order)} for order in (probes, names))
        common = [p for p in names if p in here]
        a = np.asarray(values)[np.ix_([i for i, _ in shared], [here[p] for p in common])]
        b = np.asarray(theirs)[[j for _, j in shared]][:, [there[p] for p in common]]
        r = [np.corrcoef(u[k], v[k])[0, 1] for u, v in zip(a, b) for k in [~np.isnan(u) & ~np.isnan(v)]]
        result[other] = {"shared_chips": len(r), "median_correlation": float(np.median(r)), "lowest_correlation": float(np.min(r))}
    return result


def ranked(x):
    r = rankdata(x, axis=1)
    r -= r.mean(1, keepdims=True)
    return (r / np.linalg.norm(r, axis=1, keepdims=True)).astype(np.float32)


def same_chip_and_call(gsm, probes, values, chip, other="GSE211692"):
    own = {chip[g]: i for i, g in enumerate(gsm)}
    records, names, theirs = loader.load(other)
    labels = reproduction.records_of(other)
    shared = [(own[labels[g].chip], j) for j, g in enumerate(records) if labels[g].chip in own]
    here = {p: i for i, p in enumerate(probes)}
    common = [(here[p], j) for j, p in enumerate(names) if p in here]
    a = np.asarray(values)[[i for i, _ in shared]]
    b = np.asarray(theirs)[[j for _, j in shared]]
    low = np.nanmin(a)
    similarity = ranked(np.nan_to_num(a, nan=low)[:, [i for i, _ in common]]) @ ranked(b[:, [j for _, j in common]]).T
    calls = [published.mirbit(published.columns(v, p, published.MIRBIT_NAMES)) for v, p in ((a, probes), (b, names))]
    return {"shared_chips": len(shared), "best_match_is_itself": float((similarity.argmax(1) == np.arange(len(shared))).mean()),
            "same_call": float((calls[0] == calls[1]).mean())}


def rate(call, x, chosen):
    complete = ~np.isnan(x).any(1)
    return {**audit._rate(call(x[chosen & complete]).tolist()), "left_out_blank": int((chosen & ~complete).sum())}


def describe(x, chosen):
    mirbit = rate(published.mirbit, x, chosen)
    chosen = chosen & ~np.isnan(x).any(1)
    at = {n: x[chosen, i] for i, n in enumerate(published.MIRBIT_NAMES)}
    return {"mirbit": mirbit, "medians": {n: float(np.median(v)) for n, v in at.items()},
            "rules": {f"{a} > {b}": float((at[a] > at[b]).mean()) for a, b in published.MIRBIT_RULES}}


def separating(values, warm, cold):
    x = np.asarray(values)
    usable = ~np.isnan(x[warm | cold]).any(0)
    u = mannwhitneyu(x[warm][:, usable], x[cold][:, usable], axis=0).statistic / (warm.sum() * cold.sum())
    return {"microRNAs": int(usable.sum()), "auc_above_0.9": int((u > 0.9).sum()), "auc_below_0.1": int((u < 0.1).sum())}


def shimomura():
    gsm, probes, values = loader.load("GSE73002")
    fields = metadata("GSE73002")
    group, month = np.array([group_of(fields[g][0]) for g in gsm]), np.array([month_of(fields[g][2]) for g in gsm])
    chip = {g: m[0] if (m := re.search(r"SH[0-9A-Z]{5}_Cell\d+", fields[g][2])) else g for g in gsm}
    checked = agreement(gsm, probes, values, chip)
    identity = same_chip_and_call(gsm, probes, values, chip)
    if min(identity["best_match_is_itself"], identity["same_call"]) < 0.95:
        return {"status": "values not usable", "copy_agreement": checked, "identity": identity}
    x = published.columns(values, probes, published.MIRBIT_NAMES)
    warm, cold, one_month = group == GROUPS["TS_B"], group == GROUPS["TR_B"], month == MONTH
    table = {g: describe(x, group == g) for g in GROUPS.values()}
    table |= {f"{g}_{MONTH}": describe(x, (group == g) & one_month) for g in (GROUPS["TS_B"], GROUPS["TR_B"])}
    count = lambda g: (table[g]["mirbit"]["called_cancer"], table[g]["mirbit"]["total"])
    pairs = [tuple(count(f"{GROUPS[k]}{tail}") for k in ("TS_B", "TR_B")) for tail in ("", f"_{MONTH}")]
    p804 = joblib.load(reproduction.MODELS / "p804.joblib")
    others = {"lung": (tuple(published.LUNG_WEIGHTS), lambda y: published.lung_call(published.lung_index(y))),
              "p804": (p804["mirnas"], lambda y: reproduction.p804_call(p804, y))}
    return {"planned_result": "none: copy agreement below 0.9", "status": "exploratory, outside the plan (storage-test-deviation-2.md)",
            "intervals_as_in_plan": primary_mark(pairs), "copy_agreement": checked, "identity": identity, "groups": table,
            "other_models": {k: {g: rate(call, published.columns(values, probes, names), group == g) for g in GROUPS.values()} for k, (names, call) in others.items()},
            "separating_storage_in_one_month": separating(values, warm & one_month, cold & one_month)}


def kojima():
    gsm, probes, values = loader.load("GSE59856")
    fields = metadata("GSE59856")
    disease = np.array([fields[g][1].split(": ")[1] for g in gsm])
    x = published.columns(values, probes, published.MIRBIT_NAMES)
    cancer = np.array(["cancer" in d for d in disease])
    result = describe(x, cancer)
    return {"mark": second_mark(*result["mirbit"]["interval"]), "all_cancers": result, "blank_share": float(np.isnan(np.asarray(values)).mean()),
            "by_disease": {str(d): describe(x, disease == d) for d in np.unique(disease)}}


if __name__ == "__main__":
    for name in sys.argv[1:]:
        test = {"shimomura": shimomura, "kojima": kojima}[name]
        try:
            result = test()
        except ValueError as problem:
            result = {"status": f"stopped: {problem}"}
        guard.write_json(SECONDARY / f"storage-{name}.json", result)
        print(name, result.get("mark", result.get("status")), flush=True)
