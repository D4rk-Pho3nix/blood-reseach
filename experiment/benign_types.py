import joblib
import numpy as np

import audit
import crossroute
import guard
import linking
import loader
import multimodel
import periods
import rivals
from reproduction import MODELS
from settings import HELD_OUT, PAPER, SECONDARY


def by_type(scores, group):
    return {held: multimodel.rate(scores[group == held]) for held in HELD_OUT if (group == held).any()}


def overlap(scores, chips, others):
    shared = np.array([c in others for c in chips])
    return {"shared": multimodel.rate(scores[shared]), "other": multimodel.rate(scores[~shared])}


def hospital_types():
    rows, result = linking.read_map(), {}
    for name, (caller, _) in audit.models().items():
        if name != "p008":
            scored = [s for s in audit.cancer_free_samples(rows, audit._calls_by_series(caller)) if s.hospital == audit.HOSPITAL_NAME]
            result[name] = {t or "not stated": audit._rate([s.calls[0] for s in scored if s.benign == t]) for t in ("", *HELD_OUT)}
    return result


def rebuilt_model():
    model = joblib.load(MODELS / "p804.joblib")
    return {"weights": dict(zip(model["mirnas"], map(float, model["weights"]))), "low": float(model["low"]), "high": float(model["high"]), "cut": float(model["cut"])}


def main():
    loader.require_lock("benign_types", PAPER)
    warm = rivals.warm_data()
    scores = periods.scores_of(warm)
    sarcoma = warm["label"] == "bone and soft tissue sarcomas"
    fridge = {r.chip for r in linking.read_records(crossroute.metadata_file("GSE106817"))}
    guard.write_json(SECONDARY / "benign-types.json", {
        "cancer hospital, nine series": hospital_types(),
        "benign": {name: by_type(s, warm["group"]) for name, s in scores.items()},
        "sarcomas in GSE106817": overlap(scores["miRBiT"][sarcoma], warm["chip"][sarcoma], fridge),
        "rebuilt model": rebuilt_model()})


if __name__ == "__main__":
    main()
