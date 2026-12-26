import csv
import json
import re
from collections import Counter, defaultdict
from typing import NamedTuple

import numpy as np

import loader
from settings import EXPRESSION_SETS, LINK_THRESHOLD, RESULTS, VERIFICATION, WITHOUT_CODES

CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")
LABEL_FIELD = re.compile(r"(?:disease state|disease status|patient diagnosis|disease/diagnosis|diagnosis): *(.+)", re.I)
HOSPITAL = {"Non-cancer 1": "cancer hospital", "Non-cancer 2": "geriatrics", "Non-cancer 3": "Yokohama",
            "Non-cancer A": "cancer hospital", "Non-cancer B": "geriatrics", "Non-cancer C": "Yokohama",
            "Negative prostate biopsy": "cancer hospital"}
HOSPITAL_SETS = ("GSE112264", "GSE122497", "GSE164174")
LABEL_IN_DESCRIPTION = ("GSE106817", "GSE139031")
LINKABLE_PLATFORM = "GPL21263"
SEALED = "GSE201359"
EXOSOME_CONFLICT = "exosome/serum conflict"
MIXED = re.compile(r"extraparenchymal", re.I)
OTHER = re.compile(r"borderline|intermediate|OV_others|no glioma|meningioma|cirrhosis|hepatitis|CHC|CVD patient", re.I)
CANCER_FREE = re.compile(r"non-?cancer|no cancer|negative prostate|control|benign|healthy|prostate disease|^NC$", re.I)
CANCER = re.compile(r"cancer|carcinoma|sarcoma|glioma|malignant|intraparenchymal|\bHCC\b|GIST|PCNSL|brain meta", re.I)


class Record(NamedTuple):
    series: str
    gsm: str
    platform: str
    chip: str | None
    label: str
    status: str
    hospital: str | None
    material: str


def status(label):
    for name, pattern in (("mixed", MIXED), ("other", OTHER), ("cancer-free", CANCER_FREE), ("cancer", CANCER)):
        if pattern.search(label):
            return name
    return "other"


def _label(series, fields):
    if fields.get("label"):
        return fields["label"]
    if series in LABEL_IN_DESCRIPTION:
        return next(d for d in fields["descriptions"] if not CHIP.search(d))
    if fields["source"].lower() != "serum":
        return fields["source"]
    return re.sub(r"\s*\[.*", "", fields["title"]).strip()


def read_records(path):
    series = path.stem
    rows = json.loads(path.read_text())
    samples = [{"descriptions": []} for _ in rows[0][1]]
    for key, values in rows:
        for fields, value in zip(samples, values, strict=True):
            if match := CHIP.search(value):
                fields["chip"] = match[0]
            if key.startswith("!Sample_char") and (match := LABEL_FIELD.match(value)):
                fields.setdefault("label", match[1].strip())
            elif key == "!Sample_description":
                fields["descriptions"].append(value)
            elif key in ("!Sample_title", "!Sample_geo_accession", "!Sample_platform_id"):
                fields[key.removeprefix("!Sample_")] = value
            elif key.startswith("!Sample_source_name"):
                fields["source"] = value
    labels = [_label(series, f) for f in samples]
    return [Record(series, f["geo_accession"], f["platform_id"], f.get("chip"), label, status(label),
                   HOSPITAL.get(label) if series in HOSPITAL_SETS else None,
                   "exosome" if f["source"].lower() == "exosome" else "serum") for f, label in zip(samples, labels)]


def all_records():
    paths = sorted(VERIFICATION.glob("data/*-metadata/GSE*.json"), key=lambda p: (int(re.search(r"\d+", p.stem)[0]), p.stem))
    return [r for p in paths if p.stem != SEALED for r in read_records(p)]


def standardised(values):
    x = np.array(values, dtype=np.float32)
    x -= np.nanmean(x, axis=1, keepdims=True)
    x[np.isnan(x)] = 0
    return x / np.linalg.norm(x, axis=1, keepdims=True)


def expression_links(records, profiles, block=200):
    comparable = [r for r in records if r.platform == LINKABLE_PLATFORM and r.gsm in profiles]
    codeless = [i for i, r in enumerate(comparable) if r.chip is None]
    if not codeless:
        return {}
    matrix = standardised(np.stack([profiles[r.gsm] for r in comparable]))
    links = {}
    for start in range(0, len(codeless), block):
        rows = codeless[start:start + block]
        similarity = matrix[rows] @ matrix.T
        similarity[np.arange(len(rows)), rows] = -1
        best = similarity.argmax(1)
        links |= {comparable[i].gsm: comparable[j].gsm for i, j, s in zip(rows, best, similarity.max(1)) if s >= LINK_THRESHOLD}
    return links


def _groups(records, links):
    parent = {}

    def root(key):
        while parent.setdefault(key, key) != key:
            key = parent[key]
        return key

    key_of = {r.gsm: r.chip or r.gsm for r in records}
    for gsm, partner in links.items():
        parent[root(key_of[gsm])] = root(key_of[partner])
    groups = defaultdict(list)
    for r in records:
        groups[root(key_of[r.gsm])].append(r)
    return groups.values()


def _link_type(members):
    if len({r.gsm for r in members}) > 1:
        return "expression" if any(r.chip is None for r in members) else "chip"
    only = members[0]
    if only.chip is None and only.platform != LINKABLE_PLATFORM:
        return "not linkable"
    return "chip" if len(members) > 1 else "none"


def _row(members):
    hospitals = sorted({r.hospital for r in members if r.hospital})
    states = {r.status for r in members}
    return {
        "chip": ";".join(sorted({r.chip for r in members if r.chip})),
        "datasets": ";".join(dict.fromkeys(r.series for r in members)),
        "records": ";".join(f"{r.series}:{r.gsm}" for r in members),
        "link": _link_type(members),
        "hospital": ";".join(hospitals) or "unknown",
        "status": ";".join(sorted(states)),
        "labels": ";".join(f"{r.series}:{r.label}" for r in members),
        "conflict": "yes" if {"cancer", "cancer-free"} <= states else "no",
        "exclusion": EXOSOME_CONFLICT if {r.material for r in members} == {"exosome", "serum"} else "",
    }


def merge(records, profiles):
    return [_row(members) for members in _groups(records, expression_links(records, profiles))]


def load_common(series_list):
    loaded = {s: loader.load(s) for s in series_list}
    common = sorted(set.intersection(*(set(probes) for _, probes, _ in loaded.values())))
    for series, (gsm, probes, values) in loaded.items():
        where = {p: i for i, p in enumerate(probes)}
        yield series, gsm, np.asarray(values)[:, [where[p] for p in common]]


def load_profiles(series_list):
    return {g: row for _, gsm, values in load_common(series_list) for g, row in zip(gsm, values)}


def build_map():
    records = all_records()
    same_platform = [s for s in EXPRESSION_SETS if not s.endswith("GPL18941")]
    rows = merge(records, load_profiles(same_platform))
    RESULTS.mkdir(parents=True, exist_ok=True)
    with open(RESULTS / "sample-map.csv", "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    return records, rows


def read_map():
    with open(RESULTS / "sample-map.csv", newline="") as f:
        return list(csv.DictReader(f))


def check(records, rows):
    chips = [r["chip"] for r in rows if r["chip"]]
    big = [r for r in rows if "GSE211692" in r["datasets"].split(";")]
    excluded = [r for r in rows if r["exclusion"]]
    print("records", len(records), "rows", len(rows), "links", dict(Counter(r["link"] for r in rows)))
    print("chip codes repeated in rows", len(chips) - len(set(chips)), "rows with two codes", sum(";" in c for c in chips))
    print("GSE211692 rows", len(big), "records in them", sum(r["records"].count("GSE211692:") for r in big))
    print("excluded", len(excluded), "conflicts", sum(r["conflict"] == "yes" for r in rows), "two hospitals", sum(";" in r["hospital"] for r in rows))
    print("hospitals", dict(Counter(r["hospital"] for r in rows)), "in GSE211692", dict(Counter(r["hospital"] for r in big)))
    print("codeless linked to", Counter((r["link"], r["datasets"]) for r in rows if any(s in r["datasets"] for s in WITHOUT_CODES)))


if __name__ == "__main__":
    check(*build_map())
