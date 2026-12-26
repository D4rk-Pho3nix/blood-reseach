import re

import numpy as np

import audit
import final_test
import guard
import loader
import multimodel
import published
from settings import SECONDARY


def liver_disease():
    gsm, probes, values = loader.load("GSE113740")
    names = multimodel.titles("GSE113740")
    group = np.array(["hepatitis" if re.match("Chronic Hepatitis", names[g], re.I) else "cirrhosis" if re.match("Liver Cirrhosis", names[g], re.I) else "" for g in gsm])
    chosen = group != ""
    calls = {"miRBiT": published.mirbit(published.columns(values, probes, published.MIRBIT_NAMES)),
             "lung 2020": published.lung_call(published.lung_index(published.columns(values, probes, published.LUNG_WEIGHTS)))}
    calls |= {name: multimodel.index(model, values, probes) >= 0 for name, model in multimodel.MODELS.items()}
    return {name: {"all": audit._rate(c[chosen].tolist()), **{k: audit._rate(c[group == k].tolist()) for k in ("hepatitis", "cirrhosis")}} for name, c in calls.items()}


def medians(values, probes, names, cancer, free):
    x = published.columns(values, probes, names)
    return [(float(np.nanmedian(x[cancer, i])), float(np.nanmedian(x[free, i]))) for i in range(len(names))]


def bladder_direction():
    model = multimodel.MODELS["bladder"]
    names = [f"hsa-{m}" for m in model.weights]
    gsm, probes, values = loader.load("GSE113486")
    titles = multimodel.titles("GSE113486")
    label = np.array([titles[g] for g in gsm])
    cancer, free = np.char.startswith(label, "Bladder"), np.char.startswith(np.char.lower(label), "non-cancer")
    here = medians(np.asarray(values), probes, names, cancer, free)
    cold_probes, cold, cold_cancer, cold_free = multimodel.cold_data("bladder")
    there = medians(np.asarray(cold), cold_probes, names, cold_cancer, cold_free)
    return {"groups": {"GSE113486": [int(cancer.sum()), int(free.sum())], final_test.SERIES: [int(cold_cancer.sum()), int(cold_free.sum())]},
            "microRNAs": {m: {"weight": w, "GSE113486": a, final_test.SERIES: b} for (m, w), a, b in zip(model.weights.items(), here, there)}}


if __name__ == "__main__":
    result = {"liver_disease": liver_disease(), "bladder_direction": bladder_direction()}
    guard.write_json(SECONDARY / "counter.json", result)
    for name, r in result["liver_disease"].items():
        print(name, *(f"{k} {v['called_cancer']}/{v['total']}" for k, v in r.items()))
    print(result["bladder_direction"]["groups"], *result["bladder_direction"]["microRNAs"].items(), sep="\n")
