import numpy as np
from scipy.stats import fisher_exact

import guard
import loader
import multimodel
import published
import reproduction
import training
from settings import PAPER, SECONDARY

FOUR = ("oesophagus", "liver", "stomach", "bladder")
DRAWS = 1000
SHIFTS = (0.0, 0.25, 0.5, 1.0, 2.0)
TRUE_SENSITIVITY = (0.05, 0.2, 0.5, 0.9)
MISSES = "misses cancers at -80 C"


def places(model, probes):
    ids, where = loader.probe_ids_by_name(), {p: i for i, p in enumerate(probes)}
    return [where[ids[f"hsa-{m}"]] for m in model.weights]


def shifted(model, values, probes, size):
    moved = np.array(values, dtype=np.float64)
    moved[:, places(model, probes)] -= size * np.sign(list(model.weights.values()))
    return moved


def expected_found(model, values, probes, size):
    where, weights = places(model, probes), list(model.weights.values())
    drop = size * sum(abs(w) for w in weights)
    return sum(sum(w * float(row[i]) for w, i in zip(weights, where)) + model.constant - drop >= 0 for row in values)


def count(rate):
    return rate["called_cancer"], rate["total"]


def marked(scores, false_calls):
    return MISSES in multimodel.marks(count(multimodel.rate(scores)), false_calls)


def no_difference(scores, size, false_calls, rng):
    flags, small = 0, 0
    for _ in range(DRAWS):
        order = rng.permutation(len(scores))
        fake, rest = scores[order[:size]], scores[order[size:]]
        flags += marked(fake, false_calls)
        (a, n), (b, m) = count(multimodel.rate(fake)), count(multimodel.rate(rest))
        small += int(fisher_exact([[a, n - a], [b, m - b]])[1] < 0.05)
    return {"marked": flags / DRAWS, "fisher_below_0.05": small / DRAWS, "pass": flags / DRAWS <= 0.05 and small / DRAWS <= 0.07}


def known_sensitivity(found, missed, size, false_calls, rng):
    shares = {}
    for true in TRUE_SENSITIVITY:
        flags = 0
        for _ in range(DRAWS):
            chosen = rng.choice(len(found), size, replace=False)
            flags += marked(np.where(rng.random(size) < true, found[chosen], missed[chosen]), false_calls)
        shares[str(true)] = flags / DRAWS
    good = all(shares[str(t)] >= 0.95 if t <= 0.2 else shares[str(t)] <= 0.05 for t in TRUE_SENSITIVITY)
    return {"marked": shares, "pass": good}


def transplanted(source, source_probes, target, target_probes, rows):
    result, column = np.array(target, dtype=np.float64), {p: i for i, p in enumerate(source_probes)}
    shared = [(i, column[p]) for i, p in enumerate(target_probes) if p in column]
    here, there = (list(c) for c in zip(*shared))
    result[np.ix_(rows, here)] = np.asarray(source, dtype=np.float64)[:, there]
    return result


def transplant(name, model, cancers, free, probes, rng):
    cold_probes, cold, cold_cancer, cold_free = multimodel.cold_data(name)
    rows = np.flatnonzero(cold_cancer)
    chosen = cancers[rng.choice(len(cancers), len(rows), replace=False)]
    score = lambda x, p: multimodel.index(model, x, p)
    planted = score(transplanted(chosen, probes, cold, cold_probes, rows), cold_probes)
    before, own = score(cold, cold_probes), count(multimodel.rate(score(chosen, probes)))
    into = count(multimodel.rate(planted[cold_cancer]))
    unchanged = np.array_equal(planted[cold_free], before[cold_free], equal_nan=True)
    back_rows = np.arange(len(rows))
    back = score(transplanted(np.asarray(cold)[rows], cold_probes, free[:len(rows)], probes, back_rows), probes)
    real, returned = count(multimodel.rate(before[cold_cancer])), count(multimodel.rate(back))
    passed = into == own and unchanged and returned == real
    return {"minus20_values_in_minus80_rows": into, "same_samples_at_home": own, "cancer_free_unchanged": bool(unchanged),
            "minus80_values_in_GSE211692": returned, "real_audit": real, "pass": bool(passed)}


def mirbit_checks(values, probes, rng):
    x = published.columns(values, probes, published.MIRBIT_NAMES).astype(np.float64)
    before = published.mirbit(x)
    same = published.mirbit(x + rng.uniform(-2, 2, (len(x), 1)))
    lowered = x.copy()
    lowered[:, 0::2] = x[:, 1::2] - 1
    changed, called = int((before != same).sum()), int(published.mirbit(lowered).sum())
    return {"samples": len(x), "called_before": int(before.sum()), "calls_changed_by_a_constant": changed, "called_after_lowering": called,
            "pass": changed == 0 and called == 0}


def check(name, model, cancers, free, probes, rng):
    scores = multimodel.index(model, cancers, probes)
    false_calls = count(multimodel.rate(multimodel.index(model, free, probes)))
    size = multimodel.rate(multimodel.index(model, *(lambda p, v, c, _: (np.asarray(v)[c], p))(*multimodel.cold_data(name))))["total"]
    found = scores >= 0
    enough = scores.max() / sum(abs(w) for w in model.weights.values()) + 0.1
    missed = multimodel.index(model, shifted(model, cancers, probes, enough), probes)
    known = {str(s): {"audit": count(multimodel.rate(multimodel.index(model, shifted(model, cancers, probes, s), probes)))[0],
                      "expected": int(expected_found(model, cancers, probes, s))} for s in SHIFTS}
    agree = all(v["audit"] == v["expected"] for v in known.values()) and known["0.0"]["audit"] == int(found.sum())
    return {"cancers": len(cancers), "group_size": size, "no_difference": no_difference(scores, size, false_calls, rng),
            "known_shift": {"found": known, "pass": agree}, "known_sensitivity": known_sensitivity(scores[found], missed[found], size, false_calls, rng),
            "transplant": transplant(name, model, cancers, free, probes, rng)}


def main():
    loader.require_lock("planted", PAPER)
    gsm, probes, values = loader.load("GSE211692")
    labels = reproduction.records_of("GSE211692")
    kinds = np.array([labels[g].label for g in gsm])
    x, groups, _, _, own_probes = training.eligible()
    free, rng = np.asarray(x)[groups == "outside"], np.random.default_rng(0)
    if list(own_probes) != list(probes):
        raise ValueError("the two readings of GSE211692 have different columns")
    result = {"indices": {}}
    for name in FOUR:
        model = multimodel.MODELS[name]
        result["indices"][name] = check(name, model, np.asarray(values)[kinds == model.type_minus20], free, probes, rng)
        print(name, {k: v["pass"] for k, v in result["indices"][name].items() if isinstance(v, dict)}, flush=True)
    result["mirbit"] = mirbit_checks(values, probes, rng)
    parts = [v["pass"] for r in result["indices"].values() for v in r.values() if isinstance(v, dict)] + [result["mirbit"]["pass"]]
    result["reading"] = "the audit gives the planted answer" if all(parts) else "at least one part failed"
    guard.write_json(SECONDARY / "planted.json", result)
    print(result["reading"], sum(parts), "of", len(parts))


if __name__ == "__main__":
    main()
