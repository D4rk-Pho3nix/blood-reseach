import csv, json, os, re
from collections import Counter, defaultdict
HERE = os.path.dirname(os.path.abspath(__file__))
CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")
HOSPITAL = {"Non-cancer 1": "cancer hospital", "Non-cancer 2": "geriatrics", "Non-cancer 3": "Yokohama", "Non-cancer A": "cancer hospital",
            "Non-cancer B": "geriatrics", "Non-cancer C": "Yokohama", "Negative prostate biopsy": "cancer hospital"}

def load(series):
    chip, label = {}, {}
    for _, values in json.load(open(f"{HERE}/data/geo-metadata/{series}.json")):
        for i, x in enumerate(values):
            if m := CHIP.search(x): chip[i] = m[0]
            if m := re.match(r"(?:disease state|disease status|disease|diagnosis|tissue type|sample group|group): *(.+)", x, re.I): label.setdefault(i, m[1].strip())
    return [(chip[i], label.get(i, "")) for i in range(len(chip))]

source = {}
for series in ("GSE112264", "GSE122497", "GSE164174"):
    for chip, label in load(series):
        if label in HOSPITAL: source.setdefault(chip, set()).add(HOSPITAL[label])
print("chips with a printed hospital label", len(source), "conflicts", sum(len(s) > 1 for s in source.values()))
big = load("GSE211692")
print("GSE211692 labels", Counter(l for _, l in big).most_common(25))
table = defaultdict(Counter)
for chip, label in big:
    table[label][next(iter(source[chip])) if chip in source else "not linked"] += 1
for label, row in table.items():
    if set(row) != {"not linked"} or "no" in label.lower() or "benign" in label.lower(): print("  ", label, dict(row))
lung = Counter()
for chip, label in load("GSE137140"):
    if chip in source or "on-cancer" in label: lung[(label, next(iter(source[chip])) if chip in source else "not linked", dict(big).get(chip, "absent from GSE211692"))] += 1
print("GSE137140 controls (label, linked hospital, GSE211692 label)")
for k, v in lung.most_common(): print("  ", k, v)
