import gzip
import hashlib
import json
import os
import sys
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np

import guard
from settings import DATA, EXPRESSION_SETS, PAPER, SOURCES, VERIFICATION

GEO = "https://ftp.ncbi.nlm.nih.gov/geo/series"
PROCESSED = {"GSE211692": "suppl/GSE211692_processed_data_matrix.txt.gz"}
LOCKS = {"GSE211692": ("success.json", "success.lock"), "GSE201359": ("final-test-protocol.md", "final-test-protocol.lock"),
         "retune-a": ("retune-a-protocol.md", "retune-a-protocol.lock"),
         "GSE73002": ("storage-test-plan.md", "storage-test-plan.lock"), "GSE59856": ("storage-test-plan.md", "storage-test-plan.lock"),
         "multi-model": ("multi-model-plan.md", "multi-model-plan.lock"),
         "gaudit": ("gaudit-plan.md", "gaudit-plan.lock"),
         "robustness": ("robustness-plan.md", "robustness-plan.lock"),
         "normalisation": ("normalisation-plan.md", "normalisation-plan.lock"),
         "planted": ("planted-plan.md", "planted-plan.lock"),
         "crossroute": ("crossroute-plan.md", "crossroute-plan.lock"),
         "rivals": ("gap-review/rivals-plan.md", "gap-review/rivals-plan.lock"),
         "periods": ("gap-review/periods-plan.md", "gap-review/periods-plan.lock"),
         "surgery": ("gap-review/surgery-plan.md", "gap-review/surgery-plan.lock"),
         "same_month": ("gap-review/same-month-plan.md", "gap-review/same-month-plan.lock"),
         "slide_series": ("gap-review/slide-series-plan.md", "gap-review/slide-series-plan.lock"),
         "benign_types": ("gap-review/benign-types-plan.md", "gap-review/benign-types-plan.lock"),
         "further_rules": ("gap-review/further-rules-plan.md", "gap-review/further-rules-plan.lock"),
         "later_rules": ("gap-review/later-rules-plan.md", "gap-review/later-rules-plan.lock"),
         "twelve_markers": ("gap-review/twelve-markers-plan.md", "gap-review/twelve-markers-plan.lock"),
         "thirteen_cancers": ("gap-review/thirteen-cancers-plan.md", "gap-review/thirteen-cancers-plan.lock"),
         "completion": ("gap-review/completion-plan.md", "gap-review/completion-plan.lock"),
         "rebuilt": ("gap-review/rebuilt-plan.md", "gap-review/rebuilt-plan.lock"),
         "draws": ("gap-review/draws-plan.md", "gap-review/draws-plan.lock"),
         "late_series": ("gap-review/late-series-plan.md", "gap-review/late-series-plan.lock"),
         "inside_route": ("gap-review/inside-route-plan.md", "gap-review/inside-route-plan.lock"),
         "inside_hospital": ("gap-review/inside-hospital-plan.md", "gap-review/inside-hospital-plan.lock"),
         "late_counter": ("gap-review/late-counter-plan.md", "gap-review/late-counter-plan.lock"),
         "late_liver": ("gap-review/late-liver-plan.md", "gap-review/late-liver-plan.lock"),
         "late_marker": ("gap-review/late-marker-plan.md", "gap-review/late-marker-plan.lock"),
         "seven_cancers": ("gap-review/seven-cancers-plan.md", "gap-review/seven-cancers-plan.lock"),
         "published_transfers": ("gap-review/published-transfers-plan.md", "gap-review/published-transfers-plan.lock"),
         "seven_counter": ("gap-review/seven-counter-plan.md", "gap-review/seven-counter-plan.lock")}


class LockError(RuntimeError):
    pass


def require_lock(series, paper):
    if series not in LOCKS:
        return
    subject, lock = (Path(paper) / name for name in LOCKS[series])
    if not lock.exists() or not subject.exists():
        raise LockError(f"{series}: {lock.name} or {subject.name} is missing")
    if hashlib.sha256(subject.read_bytes()).hexdigest() != lock.read_text().split()[0]:
        raise LockError(f"{series}: {subject.name} does not match {lock.name}")


def address(series):
    accession = series.split("-")[0]
    folder = f"{GEO}/{accession[:-3]}nnn/{accession}"
    return f"{folder}/{PROCESSED.get(series, f'matrix/{series}_series_matrix.txt.gz')}"


def http_fetch(url, target):
    with urllib.request.urlopen(url, timeout=120) as response, open(target, "wb") as out:
        while block := response.read(1 << 20):
            out.write(block)


def read_sources(path):
    return json.loads(Path(path).read_text()) if Path(path).exists() else {}


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def download(series, folder, fetch):
    url = address(series)
    target = folder / url.rsplit("/", 1)[1]
    if not target.exists():
        folder.mkdir(parents=True, exist_ok=True)
        temporary = target.with_name(target.name + ".part")
        fetch(url, temporary)
        os.replace(temporary, target)
    return target, {"url": url, "file": str(target.name), "bytes": target.stat().st_size, "sha256": sha256(target)}


MISSING = {"", "null"}


def _numbers(cells):
    return np.array(["nan" if (v := c.strip('"')) in MISSING else v for c in cells], dtype=np.float32)


def read_series_matrix(path):
    header, rows = None, []
    with gzip.open(path, "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!series_matrix_table_begin"):
                header = [x.strip('"') for x in next(f).rstrip("\n").split("\t")[1:]]
            elif line.startswith("!series_matrix_table_end"):
                break
            elif header is not None:
                probe, *cells = line.rstrip("\n").split("\t")
                rows.append((probe.strip('"'), _numbers(cells)))
    return header, rows


def _metadata_row(series, key):
    rows = json.loads((VERIFICATION / f"data/geo-metadata/{series}.json").read_text())
    return next(v for k, v in rows if k == key)


def probe_ids_by_name():
    lines = (VERIFICATION / "data/GPL21263.txt").read_text(errors="replace").splitlines()
    cells = [line.split("\t") for line in lines if line.startswith("MIMAT")]
    return {c[2].strip(): c[0] for c in cells}


def read_processed_matrix(path, series):
    titles, ids = _metadata_row(series, "!Sample_title"), probe_ids_by_name()
    gsm = dict(zip(titles, _metadata_row(series, "!Sample_geo_accession"), strict=True))
    with gzip.open(path, "rt", errors="replace") as f:
        header = next(f).rstrip("\n").split("\t")[1:]
        rows = [(ids[name.strip('"')], _numbers(cells)) for name, *cells in (line.rstrip("\n").split("\t") for line in f)]
    if len(gsm) != len(titles) or set(header) != set(titles):
        raise ValueError(f"{series}: sample titles do not map one to one to records")
    return [gsm[t.strip('"')] for t in header], rows


def _convert(series, source, folder):
    records, rows = read_processed_matrix(source, series) if series in PROCESSED else read_series_matrix(source)
    rows.sort(key=lambda row: row[0])
    probes = [probe for probe, _ in rows]
    if len(set(probes)) != len(probes) or any(len(v) != len(records) for _, v in rows):
        raise ValueError(f"{series}: repeated probes or rows of unequal length")
    values = np.empty((len(records), len(rows)), dtype=np.float32)
    for column, (_, row) in enumerate(rows):
        values[:, column] = row
    np.save(folder / "values.part.npy", values)
    os.replace(folder / "values.part.npy", folder / "values.npy")
    guard.write_json(folder / "index.json", {"records": records, "probes": probes})


def load(series, data=DATA, paper=PAPER, fetch=http_fetch, sources=SOURCES):
    require_lock(series, paper)
    folder = Path(data) / series
    if not (folder / "index.json").exists():
        source, entry = download(series, folder, fetch)
        known = read_sources(sources)
        if known.get(series) != entry:
            guard.write_json(sources, {**known, series: entry})
        _convert(series, source, folder)
    index = json.loads((folder / "index.json").read_text())
    return index["records"], index["probes"], np.load(folder / "values.npy", mmap_mode="r")


def _prepare(series):
    records, probes, values = load(series)
    return series, len(records), len(probes), int(np.isnan(values).sum()), float(np.nanmin(values)), round(guard.peak_memory_gb(), 2)


if __name__ == "__main__":
    for name in EXPRESSION_SETS:
        require_lock(name, PAPER)
    with ThreadPoolExecutor(6) as pool:
        fetched = dict(zip(EXPRESSION_SETS, pool.map(lambda s: download(s, DATA / s, http_fetch)[1], EXPRESSION_SETS)))
    guard.write_json(SOURCES, {**read_sources(SOURCES), **fetched})
    with ProcessPoolExecutor(3) as pool:
        for row in pool.map(_prepare, sys.argv[1:] or EXPRESSION_SETS):
            print(*row, flush=True)
