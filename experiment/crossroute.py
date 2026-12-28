import re

import numpy as np

import guard
import linking
import loader
import multimodel
import normalisation
import published
import storage
from settings import PAPER, SECONDARY

PRINTED = {
    "1": ({"miR-6836-3p": 2.692}, -24.022),
    "2": ({"miR-6075": 1.550, "miR-6836-3p": 1.236}, -24.911),
    "3": ({"miR-6075": 1.383, "miR-6836-3p": 0.980, "miR-4476": -0.329}, -19.059),
    "4": ({"miR-6075": 1.202, "miR-6799-5p": -0.927, "miR-125a-3p": -0.220, "miR-6836-3p": 0.711}, -8.549),
    "5a": ({"miR-6075": 1.132, "miR-4294": -0.143, "miR-6799-5p": -0.831, "miR-125a-3p": -0.205, "miR-6836-3p": 0.701}, -7.289),
    "5b": ({"miR-6075": 1.175, "miR-6799-5p": -0.818, "miR-125a-3p": -0.130, "miR-4530": -0.386, "miR-6836-3p": 0.681}, -5.843),
    "6a": ({"miR-6075": 1.147, "miR-4294": -0.060, "miR-6799-5p": -0.782, "miR-125a-3p": -0.127, "miR-4530": -0.373, "miR-6836-3p": 0.678}, -5.406),
    "6b": ({"miR-6075": 1.041, "miR-6880-5p": -0.257, "miR-6799-5p": -0.779, "miR-125a-3p": -0.137, "miR-6836-3p": 0.586, "miR-4476": -0.175}, -4.649),
    "7": ({"miR-6075": 1.052, "miR-6880-5p": -0.218, "miR-6799-5p": -0.749, "miR-125a-3p": -0.102, "miR-4530": -0.191, "miR-6836-3p": 0.588, "miR-4476": -0.156}, -3.844),
    "8": ({"miR-6075": 1.034, "miR-4294": -0.040, "miR-6880-5p": -0.216, "miR-6799-5p": -0.725, "miR-125a-3p": -0.100, "miR-4530": -0.183, "miR-6836-3p": 0.586,
           "miR-4476": -0.156}, -3.560),
    "9a": ({"miR-6075": 1.142, "miR-4294": 0.222, "miR-6880-5p": -0.101, "miR-6799-5p": -0.473, "miR-125a-3p": -0.057, "miR-4530": -0.433, "miR-6836-3p": 0.322,
            "miR-7114-5p": -2.189, "miR-4476": -0.259}, 9.896),
    "9b": ({"miR-6075": 1.077, "miR-4294": 0.153, "miR-6880-5p": -0.191, "miR-6799-5p": -0.454, "miR-125a-3p": -0.128, "miR-6836-3p": 0.261, "miR-4634": 0.325,
            "miR-7114-5p": -2.074, "miR-4476": -0.300}, 4.836),
    "10": ({"miR-6075": 1.138, "miR-4294": 0.231, "miR-6880-5p": -0.106, "miR-6799-5p": -0.434, "miR-125a-3p": -0.057, "miR-4530": -0.425, "miR-6836-3p": 0.272,
            "miR-4634": 0.266, "miR-7114-5p": -2.150, "miR-4476": -0.262}, 7.060)}
PRINTED_COUNTS = {"pancreatic cancer": (89, 100), "biliary tract cancer": (78, 98), "healthy control": (0, 150), "benign pancreatic or biliary tract diseases": (6, 21),
                  "colon cancer": (12, 50), "stomach cancer": (4, 50), "esophagus cancer": (10, 50), "liver cancer": (5, 52)}
TARGETS = ("pancreatic cancer", "biliary tract cancer")
FOUR = ("oesophagus", "liver", "stomach", "bladder")
AGES = {"below 60": (0, 60), "60 to 69": (60, 70), "70 and older": (70, 200)}


def model(size="4"):
    return multimodel.Model(*PRINTED[size], "GSE59856", "", "", (), "")


def metadata_file(series):
    return next((storage.VERIFICATION / "data").glob(f"*/{series}.json"))


def characteristic(series, name):
    rows = guard.read_json(metadata_file(series))
    samples = next(v for k, v in rows if k == "!Sample_geo_accession")
    values = next(v for k, v in rows if "characteristics" in k and v[0].lower().startswith(f"{name}:"))
    return {g: v.split(":", 1)[1].strip() for g, v in zip(samples, values)}


def years(text):
    return float(text) if re.fullmatch(r"\d+(\.\d+)?", text) else float("nan")


def gap(first, second):
    z = 1.959963984540054

    def wilson(hits, total):
        p, centre = hits / total, 1 + z * z / total
        half = z * np.sqrt(p * (1 - p) / total + z * z / (4 * total * total))
        return (p + z * z / (2 * total) - half) / centre, (p + z * z / (2 * total) + half) / centre

    (p, q), ((low, high), (other_low, other_high)) = (a / n for a, n in (first, second)), (wilson(*first), wilson(*second))
    return {"difference": p - q, "interval": [float(p - q - np.hypot(p - low, other_high - q)), float(p - q + np.hypot(high - p, q - other_low))]}


def overlap(first, second, edge):
    low = max(np.nanpercentile(first, edge), np.nanpercentile(second, edge))
    high = min(np.nanpercentile(first, 100 - edge), np.nanpercentile(second, 100 - edge))
    return float(low), float(high)


def by_age_and_sex(scores, men, age):
    sexes = {"men": men, "women": ~men}
    cells = {"all": np.full(len(scores), True), **sexes, **{name: (age >= a) & (age < b) for name, (a, b) in AGES.items()},
             **{f"{sex}, {name}": m & (age >= a) & (age < b) for sex, m in sexes.items() for name, (a, b) in AGES.items()}}
    complete = ~np.isnan(scores)
    return {name: multimodel.rate(scores[m]) if (m & complete).any() else None for name, m in cells.items()}


def count(rate):
    return rate["called_cancer"], rate["total"]


def reverse(warm, cold, records):
    (gsm, probes, values), (cold_gsm, cold_probes, cold_values) = warm, cold
    kinds, stage = (np.array([source[g] for g in gsm]) for source in (characteristic("GSE211692", "disease state"), characteristic("GSE211692", "stage")))
    cold_disease = characteristic("GSE59856", "disease state")
    cold_kinds = np.array([cold_disease[g] for g in cold_gsm])
    chosen = multimodel.index(model(), values, probes)
    own = multimodel.index(model(), cold_values, cold_probes)
    printed = {k: multimodel.rate(own[cold_kinds == k]) for k in PRINTED_COUNTS}
    if any(count(printed[k]) != PRINTED_COUNTS[k] for k in PRINTED_COUNTS):
        raise ValueError("the printed counts are not reproduced")
    shared = [p for p in cold_probes if p in set(probes)]
    place, cold_place = {p: i for i, p in enumerate(probes)}, {p: i for i, p in enumerate(cold_probes)}
    x, y = values[:, [place[p] for p in shared]], cold_values[:, [cold_place[p] for p in shared]]
    target = normalisation.profile(y[~np.isnan(y).any(1)])
    mapped = {k: multimodel.rate(multimodel.index(model(), normalisation.mapped(x[(kinds == k) & ~np.isnan(x).any(1)], target), shared)) for k in TARGETS}
    chips = {records[0][g].chip for g in gsm} & {records[1][g].chip for g in cold_gsm}
    sizes = {n: {"minus80": {k: multimodel.rate(multimodel.index(model(n), cold_values, cold_probes)[cold_kinds == k]) for k in TARGETS},
                 "minus20": {k: multimodel.rate(multimodel.index(model(n), values, probes)[kinds == k]) for k in TARGETS}, "cancer_free": cancer_free(model(n))} for n in PRINTED}
    found = {k: multimodel.rate(chosen[kinds == k]) for k in TARGETS}
    return {"minus80": printed, "minus20": found, "marks": {k: "misses cancers" if r["interval"][1] < 0.5 else "not marked" for k, r in found.items()},
            "minus20_by_stage": {k: {s: multimodel.rate(chosen[(kinds == k) & (stage == s)]) for s in ("1", "2", "3", "4", "NA")} for k in TARGETS},
            "minus20_mapped": mapped, "cancer_free": sizes["4"]["cancer_free"], "shared_chips": len(chips), "all_printed_formulas": sizes}


def cancer_free(chosen):
    x, groups, _, _, probes = multimodel.training.eligible()
    scores = multimodel.index(chosen, x, probes)
    return {"benign_minus20": multimodel.rate(scores[~np.isin(groups, ["cancer", "outside"])]), "outside_minus80": multimodel.rate(scores[groups == "outside"])}


def haemolysis():
    gsm, probes, values = loader.load("GSE73002")
    values, names = np.asarray(values), multimodel.titles("GSE73002")
    title = np.array([names[g] for g in gsm])
    cold, warm = np.char.startswith(title, "TR_B"), np.char.startswith(title, "TS_B")
    pair, inputs = (published.columns(values, probes, names) for names in (["hsa-miR-451a", "hsa-miR-23a-3p"], published.MIRBIT_NAMES))
    marker, called, complete = pair[:, 0] - pair[:, 1], published.mirbit(inputs), ~np.isnan(inputs).any(1)
    result = {"median": {"-20 C": float(np.nanmedian(marker[warm])), "-80 C": float(np.nanmedian(marker[cold]))}, "blank": int(np.isnan(marker[warm | cold]).sum())}
    for name, edge in (("percentiles 5 to 95", 5), ("full range", 0)):
        low, high = overlap(marker[warm], marker[cold], edge)
        inside = complete & (marker >= low) & (marker <= high)
        result[name] = {"range": [low, high], "-20 C": multimodel.audit._rate(called[warm & inside].tolist()), "-80 C": multimodel.audit._rate(called[cold & inside].tolist())}
    return result


def age_and_sex(warm, cold):
    result = {}
    for name in FOUR:
        m, parts = multimodel.MODELS[name], {}
        for route, (gsm, probes, values), series, kind, sex in (("-20 C", warm, "GSE211692", m.type_minus20, "sex"), ("-80 C", cold, "GSE59856", multimodel.MINUS80.get(name), "gender")):
            if kind is None:
                continue
            disease, sexes, ages = (characteristic(series, c) for c in ("disease state", sex, "age"))
            own = np.array([disease[g] == kind for g in gsm])
            men, age = np.array([sexes[g].lower().startswith("m") for g in gsm]), np.array([years(ages[g]) for g in gsm])
            parts[route] = by_age_and_sex(multimodel.index(m, values, probes)[own], men[own], age[own])
        result[name] = parts
    return result


def stomach(warm, cold):
    m = multimodel.MODELS["stomach"]
    names = [f"hsa-{p}" for p in m.weights]

    def mean(data, series, kind):
        disease = characteristic(series, "disease state")
        own = np.array([disease[g] == kind for g in data[0]])
        return np.nanmean(published.columns(data[2], data[1], names)[own], 0)

    change = mean(cold, "GSE59856", "stomach cancer") - mean(warm, "GSE211692", m.type_minus20)
    return {p: {"change": float(c), "weight": w, "effect": float(c * w)} for (p, w), c in zip(m.weights.items(), change)}


def main():
    loader.require_lock("crossroute", PAPER)
    warm, cold = (tuple(loader.load(s)) for s in ("GSE211692", "GSE59856"))
    warm, cold = ((g, p, np.asarray(v)) for g, p, v in (warm, cold))
    back = reverse(warm, cold, [{r.gsm: r for r in linking.read_records(metadata_file(s))} for s in ("GSE211692", "GSE59856")])
    models, breast = (guard.read_json(SECONDARY / f"{n}.json") for n in ("multi-model", "storage-shimomura"))
    gaps = {n: gap(count(models[n]["gse211692"]["own_cancer_minus20"]), count(models[n]["minus80"]["cancers"])) for n in FOUR}
    gaps |= {k: gap(count(back["minus80"][k]), count(back["minus20"][k])) for k in TARGETS}
    gaps["miRBiT, breast, one hospital"] = gap(*(count(breast["groups"][g]["mirbit"]) for g in ("breast_cancer_minus20", "breast_cancer_minus80")))
    result = {"reverse": back, "haemolysis": haemolysis(), "age_and_sex": age_and_sex(warm, cold), "gaps": gaps, "stomach": stomach(warm, cold)}
    guard.write_json(SECONDARY / "crossroute.json", result)


if __name__ == "__main__":
    main()
