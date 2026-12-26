import numpy as np

import loader
from settings import GATE, RECONSTRUCTIONS

MIRBIT_RULES = (("hsa-miR-4258", "hsa-miR-4730"), ("hsa-miR-663a", "hsa-miR-1228-5p"),
                ("hsa-miR-6787-5p", "hsa-miR-6800-5p"), ("hsa-miR-1469", "hsa-miR-1268a"))
MIRBIT_NAMES = tuple(name for rule in MIRBIT_RULES for name in rule)
LUNG_WEIGHTS = {"hsa-miR-1268b": -3.56049, "hsa-miR-6075": 1.99039}
LUNG_CONSTANT = 16.7999


def columns(values, probes, names):
    ids, where = loader.probe_ids_by_name(), {p: i for i, p in enumerate(probes)}
    return np.asarray(values)[:, [where[ids[n]] for n in names]]


def mirbit(values, names=MIRBIT_NAMES):
    at = {n: values[:, i] for i, n in enumerate(names)}
    votes = np.stack([at[a] > at[b] for a, b in MIRBIT_RULES], axis=1)
    total = votes.sum(1)
    return (total > 2) | ((total == 2) & votes[:, 0])


def lung_index(values, names=tuple(LUNG_WEIGHTS)):
    return values.astype(np.float64) @ np.array([LUNG_WEIGHTS[n] for n in names]) + LUNG_CONSTANT


def lung_call(index):
    return index >= 0


def gate(published, own):
    missed = any(round(abs(p - o), 9) > GATE for p, o in zip(published, own, strict=True))
    return "failed" if missed else "passed"


def rates(called, cancer):
    return float(called[cancer].mean()), float(1 - called[~cancer].mean())


def record(name, published, own):
    return {"name": name, "published": dict(zip(("sensitivity", "specificity"), published)),
            "own": dict(zip(("sensitivity", "specificity"), own)),
            "difference": dict(zip(("sensitivity", "specificity"), (o - p for p, o in zip(published, own)))),
            "status": gate(published, own)}


def reconstruction_record(key, published, own):
    spec = RECONSTRUCTIONS[key]
    return {**record(spec["name"], published, own), "unprinted_choices": list(spec["unprinted_choices"])}
