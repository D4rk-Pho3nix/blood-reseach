import gzip
import re
import sys
import tempfile
from collections.abc import Callable
from functools import partial
from pathlib import Path
from typing import NamedTuple

import joblib
import numpy as np
from threadpoolctl import threadpool_limits

import audit
import cutoff
import guard
import linking
import loader
import lock
import pairs
import published
import reproduction
import training
from settings import (ARMS, DATA, FINAL_SEED, HELD_OUT, HIGHEST_LOG2, PAPER, PRIMARY_THREADS, ROOT, SECONDARY, SOURCES, UNDETECTED_LOG2,
                      VERIFICATION)

SERIES = "GSE201359"
RESULT = "final-test"
METADATA = VERIFICATION / f"data/extra-metadata/{SERIES}.json"
GROUPS = {("YMC", "UC"): "yokohama_cancers", ("YMC", "DM"): "yokohama_controls", ("YMC", "HV"): "yokohama_controls",
          ("KCC", "UC"): "kanagawa_cancers"}
CODE = ("audit", "cutoff", "final_test", "guard", "linking", "loader", "lock", "metrics", "pairs", "preprocessing", "published",
        "reproduction", "secondary", "settings", "training")
LOCKED_FILES = (*(f"data/models/{n}.joblib" for n in ("p804", "final-pairs", *(f"final-{arm}" for arm in ARMS))),
                *(f"experiment/{n}.py" for n in CODE), "experiment/requirements.lock",
                *(str(p.relative_to(ROOT)) for p in (METADATA, VERIFICATION / "data/GPL21263.txt", PAPER / "retune-a-protocol.md")))
FILE_ROW = re.compile(r"^\| `([^`]+)` \| `([0-9a-f]{64})` \|", re.M)
NOTES = {
    "previous_use": "GSE201359 was used before as the external dataset of p055 (Cancer Medicine 2024, doi:10.1002/cam4.70338)",
    "scan_periods": "cancers were scanned from Apr 2017 to Nov 2018, controls from Dec 2018 to Feb 2019, so cancer status and scan period cannot be separated",
    "excluded_patients": "the source paper excluded 2 of the 128 cancer patients; they could not be identified in GEO and are included here",
    "retuned_models": "exploratory: the learned cut-off comes from a redesign made after attempt 1 failed",
}


class AlreadyRun(RuntimeError):
    pass


class Sample(NamedTuple):
    gsm: str
    chip: str
    group: str


class Locked(NamedTuple):
    name: str
    probes: list
    call: Callable
    training: set


def samples():
    titles = next(values for key, values in guard.read_json(METADATA) if key == "!Sample_title")
    return [Sample(r.gsm, r.chip, GROUPS[title[:3], r.label]) for title, r in zip(titles, linking.read_records(METADATA), strict=True)]


def marks(cancers, controls):
    rules = {"disease signal": cancers >= 78 and controls <= 4, "poor detection": cancers <= 32, "high false positives": controls >= 33}
    return [name for name, applies in rules.items() if applies] or ["inconclusive"]


def require_files(protocol, files, root=ROOT):
    listed = dict(FILE_ROW.findall(protocol))
    wrong = [f for f in files if listed.get(f) != loader.sha256(root / f)]
    if wrong:
        raise loader.LockError(f"not as listed in the protocol: {', '.join(wrong)}")


def shared_samples(models):
    chips = {s.chip for s in samples()}
    shared = {key: len(chips & m.training) for key, m in models.items()}
    if any(shared.values()):
        raise ValueError(f"samples shared with training data: {shared}")
    return shared


def arm_call(model, cut, x):
    return cutoff.log_odds(model.predict_proba(x)[:, 1]) >= cut


def arm_models(arm):
    saved = joblib.load(reproduction.MODELS / f"final-{arm}.joblib")
    return {f"{arm}__{key}": Locked(f"{arm}, {text}", saved["probes"], partial(arm_call, saved["model"], cut), set(saved["training_chips"]))
            for key, text, cut in (("fixed", "cut-off 0.5", 0.0), ("learned", "learned cut-off", saved["cut"]))}


def locked_models():
    ids = loader.probe_ids_by_name()
    p804, pair = (joblib.load(reproduction.MODELS / f"{n}.joblib") for n in ("p804", "final-pairs"))
    chips = {series: {r.chip for r in reproduction.records_of(series).values()} for series in ("GSE211692", "GSE137140")}
    models = {
        "mirbit": Locked("miRBiT", [ids[n] for n in published.MIRBIT_NAMES], published.mirbit, chips["GSE211692"]),
        "lung": Locked("2020 lung model (p793)", [ids[n] for n in published.LUNG_WEIGHTS],
                       lambda x: published.lung_call(published.lung_index(x)), chips["GSE137140"]),
        "p804": Locked("p804 4-microRNA model (reconstruction)", [ids[n] for n in p804["mirnas"]],
                       partial(reproduction.p804_call, p804), set(p804["training_chips"])),
        "pair_classifier": Locked("pair classifier", pair["probes"], partial(pairs.call, chosen=pair["pairs"]), set(pair["training_chips"]))}
    return models | {key: model for arm in ARMS for key, model in arm_models(arm).items()}


def model_result(model, x, places):
    undetected = np.isnan(x)
    called = model.call(np.where(undetected, np.float32(UNDETECTED_LOG2), x))
    rates = {g: audit._rate(called[places == g]) for g in dict.fromkeys(GROUPS.values())}
    return called, {"name": model.name, **rates, "marks": marks(rates["yokohama_cancers"]["called_cancer"], rates["yokohama_controls"]["called_cancer"]),
                    "probes": len(model.probes), "undetected_values": {g: int(undetected[places == g].sum()) for g in rates}}


def evaluate(gsm, probes, values, models):
    group = {s.gsm: s.group for s in samples()}
    if len(gsm) != len(group) or set(gsm) != set(group):
        raise ValueError(f"{SERIES}: records differ from the metadata")
    where = {p: i for i, p in enumerate(probes)}
    absent = sorted({p for m in models.values() for p in m.probes} - where.keys())
    if absent:
        raise ValueError(f"{len(absent)} probes are missing: {absent[:5]}")
    x, places = np.asarray(values), np.array([group[g] for g in gsm])
    if np.nanmax(x) > HIGHEST_LOG2:
        raise ValueError(f"values above {HIGHEST_LOG2:g} are not on the log2 scale")
    scored = {key: model_result(m, x[:, [where[p] for p in m.probes]], places) for key, m in models.items()}
    result = {"dataset": SERIES, "primary": "mirbit", "notes": NOTES, "models": {key: r for key, (_, r) in scored.items()}}
    return result, {"gsm": np.array(gsm), **{key: called for key, (called, _) in scored.items()}}


def run(paper=PAPER, data=DATA, out=SECONDARY, fetch=loader.http_fetch, sources=SOURCES, progress=training.PROGRESS):
    loader.require_lock(SERIES, paper)
    if (out / f"{RESULT}.json").exists():
        raise AlreadyRun(f"{RESULT}.json exists; every locked model runs once")
    protocol = (paper / loader.LOCKS[SERIES][0]).read_text()
    require_files(protocol, LOCKED_FILES)
    if lock.LOCK.read_text() != lock.installed():
        raise loader.LockError("requirements.lock differs from the environment")
    models = locked_models()
    shared = shared_samples(models)

    def unit(_):
        result, calls = evaluate(*loader.load(SERIES, data, paper, fetch, sources), models)
        return {**result, "protocol_sha256": loader.sha256(paper / loader.LOCKS[SERIES][0]), "shared_samples": shared}, calls

    if not guard.run_batch([RESULT], unit, out, progress):
        raise MemoryError("stopped by the memory guard before any value was read")


def fit():
    loader.require_lock("retune-a", PAPER)
    x, groups, slides, chips, probes = training.eligible()
    sites = pairs.sources(groups, chips)
    split = training.build_split(groups, slides, None, FINAL_SEED)
    for arm, share in ARMS.items():
        rows = np.concatenate([split.train_cancers, training.arm_controls(split, share)])
        cancer, names = sites[rows] == "cancer", sites[rows]
        with threadpool_limits(cutoff.FOLD_THREADS):
            rng = np.random.default_rng([FINAL_SEED, len(HELD_OUT), 7])
            scores = cutoff.out_of_group_scores(x[rows], names, slides[rows], rng, training.fit_primary)
        cut = cutoff.learn(scores[cancer], {g: scores[names == g] for g in np.unique(names[~cancer])})
        with threadpool_limits(PRIMARY_THREADS):
            model = training.fit_primary(x[rows], cancer, None)
        joblib.dump({"model": model, "cut": cut, "probes": probes, "training_chips": chips[rows].tolist()}, reproduction.MODELS / f"final-{arm}.joblib")
        if arm == "mixed_controls":
            chosen = pairs.fit(x[rows], sites[rows])
            used = sorted({i for pair in chosen for i in pair})
            joblib.dump({"pairs": [(used.index(a), used.index(b)) for a, b in chosen], "probes": [probes[i] for i in used],
                         "training_chips": chips[rows].tolist()}, reproduction.MODELS / "final-pairs.joblib")
        print(arm, "cut", cut, {str(g): int((names == g).sum()) for g in np.unique(names)}, flush=True)


def made_up_matrix(_, target):
    gsm, probes = [s.gsm for s in samples()], list(loader.probe_ids_by_name().values())
    rng = np.random.default_rng(FINAL_SEED)
    lines = ["!series_matrix_table_begin", "\t".join(['"ID_REF"', *(f'"{g}"' for g in gsm)])]
    for probe in probes:
        values = rng.normal(6, 3, len(gsm))
        lines.append("\t".join([f'"{probe}"', *("" if hidden else f"{v:.3f}" for v, hidden in zip(values, rng.random(len(gsm)) < 0.05))]))
    target.write_bytes(gzip.compress("\n".join([*lines, "!series_matrix_table_end", ""]).encode()))


def dry_run(protocol):
    with tempfile.TemporaryDirectory() as name:
        place = Path(name)
        (place / loader.LOCKS[SERIES][0]).write_text(protocol)
        store_hash(place)
        settings = {"paper": place, "data": place / "data", "out": place / "out", "fetch": made_up_matrix, "sources": place / "sources.json",
                    "progress": place / "progress.jsonl"}
        run(**settings)
        first = (place / f"out/{RESULT}.json").read_bytes()
        try:
            run(**settings)
        except AlreadyRun:
            print("dry run on made-up data passed:", len(guard.read_json(place / f"out/{RESULT}.json")["models"]), "entries, second run refused")
        else:
            raise RuntimeError("the second dry run was not refused")
        if (place / f"out/{RESULT}.json").read_bytes() != first:
            raise RuntimeError("the second dry run changed the first result")


def store_hash(paper):
    subject, stored = (paper / name for name in loader.LOCKS[SERIES])
    stored.write_text(loader.sha256(subject) + "\n")


def lock_protocol():
    if (DATA / SERIES).exists() or (SECONDARY / f"{RESULT}.json").exists():
        raise loader.LockError(f"{SERIES} was already opened; the protocol can no longer change")
    protocol = (PAPER / loader.LOCKS[SERIES][0]).read_text()
    dry_run(protocol)
    store_hash(PAPER)


if __name__ == "__main__":
    {"fit": fit, "lock": lock_protocol, "run": run}[sys.argv[1]]()
