import re

import numpy as np
from scipy.stats import rankdata

import audit
import final_test
import guard
import loader
import multimodel
import published
import reproduction
import storage
import training
from settings import BOOTSTRAPS, PAPER, SECONDARY

THREE = ("oesophagus", "liver", "stomach")


def mapped(x, target):
    places = np.arange(1, len(target) + 1)
    return np.stack([np.interp(rankdata(row), places, target) for row in x])


def profile(x):
    return np.sort(x, axis=1).mean(0)


def reading(forward, reverse):
    if reverse["interval"][0] > 0.5:
        return "normalisation explains the missed cancers for this index"
    if forward["interval"][0] > 0.5 and reverse["interval"][1] < 0.5:
        return "the shape of the value distribution does not explain the missed cancers"
    return "normalisation contributes or cannot be excluded"


def slide_rate(scores, slides):
    known = ~np.isnan(scores)
    return audit._rate([bool((scores[known & (slides == s)] >= 0).any()) for s in np.unique(slides[known])])


def slide_auc(scores, cancer, free, slides, seed=0):
    known = ~np.isnan(scores) & (cancer | free)
    members = [np.flatnonzero(known & (slides == s)) for s in np.unique(slides[known])]
    rng, drawn = np.random.default_rng(seed), []
    while len(drawn) < BOOTSTRAPS:
        pick = np.concatenate([members[i] for i in rng.integers(len(members), size=len(members))])
        if cancer[pick].any() and free[pick].any():
            drawn.append(multimodel._auc(scores[pick[cancer[pick]]], scores[pick[free[pick]]]))
    return {"slides": len(members), "interval": [float(q) for q in np.quantile(drawn, [0.025, 0.975])]}


def shared_values():
    far_gsm, far_probes, far = loader.load("GSE59856")
    gsm, probes, values = loader.load("GSE211692")
    common = [p for p in probes if p in set(far_probes)]
    pick = lambda x, names: np.asarray(x, dtype=np.float64)[:, [names.index(p) for p in common]]
    return common, (gsm, pick(values, list(probes))), (far_gsm, pick(far, list(far_probes)))


def distribution_check():
    common, (gsm, near), (far_gsm, far) = shared_values()
    whole = ~np.isnan(far).any(1)
    fields = storage.metadata("GSE59856")
    disease = np.array([fields[g][1].split(": ")[1] for g in far_gsm])
    records = reproduction.records_of("GSE211692")
    kinds = np.array([records[g].label for g in gsm])
    _, groups, _, chips, _ = training.eligible()
    group_of = dict(zip(chips.tolist(), groups.tolist()))
    group = np.array([group_of.get(records[g].chip, "") for g in gsm])
    forward, reverse = mapped(near, profile(far[whole])), mapped(far[whole], profile(near[group != ""]))
    disease, result = disease[whole], {"shared_microRNAs": len(common), "GSE59856_samples_without_blanks": int(whole.sum())}
    for name in THREE:
        model = multimodel.MODELS[name]
        there, back = (multimodel.index(model, x, common) for x in (forward, reverse))
        found = {"forward": {"cancers": multimodel.rate(there[kinds == model.type_minus20]), "cancer_hospital": multimodel.rate(there[~np.isin(group, ["", "cancer", "outside"])]),
                             "outside": multimodel.rate(there[group == "outside"])},
                 "reverse": {"cancers": multimodel.rate(back[disease == multimodel.MINUS80[name]]), "healthy": multimodel.rate(back[disease == "healthy control"])}}
        result[name] = {**found, "reading": reading(found["forward"]["cancers"], found["reverse"]["cancers"])}
    return result


def slides_of(name):
    if name == "bladder":
        chip = {s.gsm: s.chip for s in final_test.samples()}
        return np.array([chip[g].split("_")[0] for g in loader.load(final_test.SERIES)[0]])
    fields = storage.metadata("GSE59856")
    return np.array([re.search(r"SH[0-9A-Z]{5}", fields[g][2])[0] for g in loader.load("GSE59856")[0]])


def slide_check():
    result = {}
    for name in (*THREE, "bladder"):
        probes, values, cancer, free = multimodel.cold_data(name)
        scores, slides = multimodel.index(multimodel.MODELS[name], values, probes), slides_of(name)
        result[name] = {"slides_with_a_call": slide_rate(scores[cancer], slides[cancer]), "auc": slide_auc(scores, cancer, free, slides),
                        "slides_with_both_groups": len(set(slides[cancer]) & set(slides[free]))}
    gsm, probes, values = loader.load("GSE73002")
    fields, records = storage.metadata("GSE73002"), reproduction.records_of("GSE73002")
    cold = np.array([storage.group_of(fields[g][0]) == storage.GROUPS["TR_B"] for g in gsm])
    calls = np.where(published.mirbit(published.columns(values, probes, published.MIRBIT_NAMES)[cold]), 1.0, -1.0)
    result["miRBiT, GSE73002"] = {"slides_with_a_call": slide_rate(calls, np.array([records[g].chip.split("_")[0] for g in gsm])[cold])}
    return result


if __name__ == "__main__":
    loader.require_lock("normalisation", PAPER)
    result = {"distribution": distribution_check(), "slides": slide_check()}
    guard.write_json(SECONDARY / "normalisation.json", result)
    for part in result.values():
        for name, r in part.items():
            print(name, r)
