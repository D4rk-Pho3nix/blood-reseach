import re

import numpy as np

import audit
import crossroute
import guard
import linking
import loader
import multimodel
import published
import rivals
from settings import PAPER, SECONDARY

SMALLEST = 20
OWN = {**{n: m.type_minus20 for n, m in rivals.INDICES.items() if m.type_minus20}, "glioma": "intraparenchymal brain tumors"}


def votes(data):
    inputs = published.columns(data["values"], data["probes"], published.MIRBIT_NAMES)
    return np.where(np.isnan(inputs).any(1), np.nan, np.where(published.mirbit(inputs), 1.0, -1.0))


def scores_of(data):
    return {n: multimodel.index(m, data["values"], data["probes"]) for n, m in rivals.INDICES.items()} | {"miRBiT": votes(data)}


def groups_of(warm):
    kinds = {k: warm["label"] == k for k in np.unique(warm["label"]) if linking.status(k) == "cancer"}
    return {**kinds, "benign patients": rivals.benign_of(warm), "outside controls": warm["group"] == "outside"}


def monthly(scores, chosen, months):
    usable = chosen & ~np.isnan(scores)
    return {m: multimodel.rate(scores[usable & (months == m)]) for m in np.unique(months[usable]) if m and (usable & (months == m)).sum() >= SMALLEST}


def extremes(rates):
    share = lambda m: rates[m]["called_cancer"] / rates[m]["total"]
    low, high = min(rates, key=share), max(rates, key=share)
    return {"months": len(rates), "lowest": [low, rates[low]], "highest": [high, rates[high]], "difference": share(high) - share(low)}


def swings(warm, scores):
    result = {}
    for name, s in scores.items():
        built = {r.chip for r in linking.read_records(crossroute.metadata_file(rivals.INDICES[name].series))} if name != "miRBiT" else set()
        new = np.array([c not in built for c in warm["chip"]])
        rates = {g: monthly(s, m & new, warm["month"]) for g, m in groups_of(warm).items()}
        result[name] = {g: {"range": extremes(r), "by_month": r} for g, r in rates.items() if len(r) >= 2}
    return result


def same_month(warm, scores):
    result, cancer = {}, np.array([linking.status(k) == "cancer" for k in warm["label"]])
    for name, kind in OWN.items():
        s, own = scores[name], warm["label"] == kind
        usable = ~np.isnan(s)
        months = [m for m in np.unique(warm["month"][own]) if m]
        benign = sorted(set(warm["month"][rivals.benign_of(warm)]) & set(months))
        against = {}
        for m in months:
            here = usable & (warm["month"] == m)
            for title, other in (("other cancers", cancer & ~own), ("outside controls", warm["group"] == "outside")):
                if min((here & own).sum(), (here & other).sum()) >= SMALLEST:
                    against[f"{m}, {title}"] = {"auc": multimodel.auc(s[here & own], s[here & other]), "own": multimodel.rate(s[here & own]), "other": multimodel.rate(s[here & other])}
        result[name] = {"months_shared_with_benign": benign, "benign_in_shared_months": int(np.isin(warm["month"][rivals.benign_of(warm)], benign).sum()),
                        "own_in_shared_months": int(np.isin(warm["month"][own], benign).sum()), "against": against}
    return result


def one_hospital(warm):
    old = rivals.load("GSE73002")
    names = multimodel.titles("GSE73002")
    title = np.array([names[g] for g in old["gsm"]])
    files = guard.read_json(crossroute.metadata_file("GSE73002"))
    names_of_files = dict(zip(next(v for k, v in files if k == "!Sample_geo_accession"), next(v for k, v in files if k == "!Sample_supplementary_file")))
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", names_of_files[g])) else "" for g in old["gsm"]])
    routes = {"-20 C": np.char.startswith(title, "TS_B"), "-80 C": np.char.startswith(title, "TR_B")}
    benign, trained, scores = np.char.startswith(title, "TS_G"), set(warm["chip"].tolist()), scores_of(old)
    early = {r: m & np.char.startswith(day, "201409") for r, m in routes.items()}
    pair = {r: {"miRBiT": multimodel.rate(scores["miRBiT"][m]), "Breast 2016": multimodel.rate(scores["breast 2016"][m]), "days": sorted(set(day[m])), "slides": sorted({c.split("_")[0] for c in old["chip"][m]}),
                "also_in_GSE211692": sum(c in trained for c in old["chip"][m])} for r, m in early.items()}
    inside = {}
    for period, chosen in (("all", np.full(len(day), True)), ("May 2015", np.char.startswith(day, "201505"))):
        for name, s in scores.items():
            a, b = (rivals.known(s[m & chosen]) for m in routes.values())
            inside.setdefault(name, {})[period] = {"-20 C": multimodel.rate(a), "-80 C": multimodel.rate(b), "auc_of_route": float(multimodel._auc(a, b)), "median": [float(np.median(a)), float(np.median(b))]}
    return {"September 2014": pair, "breast index against benign breast disease": rivals.compare(scores["breast 2016"][routes["-20 C"]], scores["breast 2016"][benign]), "all indices": inside}


def own_types(warm):
    cold, result = rivals.load("GSE59856"), {}
    for route, data, kinds in (("-80 C", cold, list(rivals.TYPES.values())), ("-20 C", warm, list(rivals.TYPES))):
        s = multimodel.index(rivals.INDICES["pancreatic and biliary"], data["values"], data["probes"])
        own = np.isin(data["label"], crossroute.TARGETS)
        result[route] = rivals.compare(s[own], s[np.isin(data["label"], kinds) & ~own])
    return result


def main():
    loader.require_lock("periods", PAPER)
    warm = rivals.warm_data()
    scores = scores_of(warm)
    guard.write_json(SECONDARY / "periods.json", {"swings": swings(warm, scores), "same_month": same_month(warm, scores), "one_hospital": one_hospital(warm), "own_types": own_types(warm)})


if __name__ == "__main__":
    main()
