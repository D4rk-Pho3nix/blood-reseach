import hashlib
import itertools
import json

import numpy as np

import guard
import linking
from settings import LINK_TEST_SETS, LINK_THRESHOLD, SECONDARY, VERIFICATION, WITHOUT_CODES


def chip_codes(series):
    return {r.gsm: r.chip for r in linking.read_records(VERIFICATION / f"data/geo-metadata/{series}.json")}


def scores(found, truth):
    hits = len(found & truth)
    return {"true_repeats": len(truth), "repeats_found": hits, "false_links": len(found) - hits,
            "recall": hits / len(truth) if truth else None, "precision": hits / len(found) if found else None}


def similar_pairs(a, b, block=1000):
    return {(start + i, j) for start in range(0, len(a), block)
            for i, j in zip(*map(np.ndarray.tolist, np.nonzero(a[start:start + block] @ b.T >= LINK_THRESHOLD)))}


def exact_pairs(a, b):
    def digest(row):
        return hashlib.md5(np.round(row.astype(np.float64), 2).tobytes()).hexdigest()

    where = {}
    for j, row in enumerate(b):
        where.setdefault(digest(row), []).append(j)
    return {(i, j) for i, row in enumerate(a) for j in where.get(digest(row), [])}


def true_pairs(a, b):
    where = {chip: j for j, chip in enumerate(b)}
    return {(i, where[chip]) for i, chip in enumerate(a) if chip in where}


def pairs_inside(series):
    (_, _, x), = linking.load_common([series])
    unit = linking.standardised(x)
    found = sum(int((unit[i] @ unit[i + 1:].T >= LINK_THRESHOLD).sum()) for i in range(len(unit) - 1))
    return {"records": len(unit), "pairs": len(unit) * (len(unit) - 1) // 2, "pairs_at_or_above_threshold": found}


def values_and_codes(series_list):
    values, codes = {}, {}
    for series, gsm, x in linking.load_common(series_list):
        chip = chip_codes(series)
        values[series], codes[series] = x, [chip[g] for g in gsm]
    return values, codes


if __name__ == "__main__":
    values, codes = values_and_codes(LINK_TEST_SETS)
    unit = {s: linking.standardised(v) for s, v in values.items()}
    pairs = {}
    for a, b in itertools.combinations(LINK_TEST_SETS, 2):
        truth = true_pairs(codes[a], codes[b])
        pairs[f"{a} x {b}"] = {"similarity_0.97": scores(similar_pairs(unit[a], unit[b]), truth),
                               "exact_matching": scores(exact_pairs(values[a], values[b]), truth)}
        print(a, b, json.dumps(pairs[f"{a} x {b}"]), flush=True)
    guard.write_json(SECONDARY / "linking.json", {"threshold": LINK_THRESHOLD, "pairs": pairs, "doppelgangR": "pending",
                                                  "inside_sets_without_codes": {s: pairs_inside(s) for s in WITHOUT_CODES}})
    print("peak GB", round(guard.peak_memory_gb(), 2))
