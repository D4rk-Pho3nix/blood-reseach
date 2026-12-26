import itertools, json, os, re, sys
from collections import Counter
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); NPY = sys.argv[1]
SETS = ("GSE112264", "GSE122497", "GSE137140", "GSE164174")
CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")
HOSPITAL = {"Non-cancer 1": "cancer hospital", "Non-cancer 2": "geriatrics", "Non-cancer 3": "Yokohama", "Non-cancer A": "cancer hospital", "Non-cancer B": "geriatrics", "Non-cancer C": "Yokohama"}

def meta(series):
    chip, label = {}, {}
    for _, values in json.load(open(f"{HERE}/data/geo-metadata/{series}.json")):
        for i, x in enumerate(values):
            if m := CHIP.search(x): chip[i] = m[0]
            if m := re.match(r"(?:disease state|disease status): *(.+)", x, re.I): label[i] = m[1].strip()
    return [chip[i] for i in range(len(chip))], [label.get(i, "") for i in range(len(chip))]

def unit(series):
    x = np.load(f"{NPY}/m_{series}.npy").astype(np.float32)
    x -= x.mean(1, keepdims=True)
    return x / np.linalg.norm(x, axis=1, keepdims=True)

M = {g: unit(g) for g in SETS}; META = {g: meta(g) for g in SETS}
assert all(len(META[g][0]) == len(M[g]) for g in SETS)
same, other = [], []
for a, b in itertools.combinations(SETS, 2):
    r = M[a] @ M[b].T
    where = {c: j for j, c in enumerate(META[b][0])}
    for i, c in enumerate(META[a][0]):
        j = where.get(c)
        if j is not None:
            same.append(float(r[i, j])); r[i, j] = -1
    other.append(r[r > 0.9].ravel())
same, other = np.array(same), np.concatenate(other)
print("true repeat pairs", len(same), "lowest similarity", round(float(same.min()), 4))
print("different-chip pairs above 0.9:", len(other), "highest", round(float(other.max()), 5))
for t in (.95, .97, .98, .985, .99, .995, .999):
    tp, fp = int((same >= t).sum()), int((other >= t).sum())
    print(f"  threshold {t}: recall {tp / len(same):.4f} precision {tp / max(tp + fp, 1):.4f} false links {fp}")
a = dict(zip(*META["GSE122497"])); b = dict(zip(*META["GSE164174"]))
both = [(HOSPITAL[a[c]], HOSPITAL[b[c]]) for c in a if c in b and a[c] in HOSPITAL and b[c] in HOSPITAL]
print("hospital label known in both sets", len(both), "agree", sum(x == y for x, y in both), dict(Counter(both)))
