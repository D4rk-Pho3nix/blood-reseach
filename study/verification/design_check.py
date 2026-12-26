import json, re
from collections import Counter, defaultdict
import hidden_label_check as h
big = h.load("GSE211692")
print("records", len(big), "distinct chips", len({c for c, _ in big}))
fields = defaultdict(dict)
for _, values in json.load(open(f"{h.HERE}/data/geo-metadata/GSE211692.json")):
    for i, x in enumerate(values):
        if m := re.match(r"(sex|gender|age)[^:]*: *(.+)", x, re.I): fields[i][m[1].lower()] = m[2]
print("records with age or sex", sum(bool(v) for v in fields.values()))
TYPES = {"benign disease in the prostate": "prostate", "benign disease in the bone and soft tissue": "bone_soft_tissue", "benign disease in the breast": "breast_ovary", "benign disease in the ovary": "breast_ovary"}
conflict = {c for s in ("GSE137140", "GSE106817", "GSE113740", "GSE112264", "GSE113486", "GSE122497", "GSE164174") for c, l in h.load(s) if re.search(r"non-?cancer|negative prostate|control|benign", l, re.I)}
cancer = [(c, l) for c, l in big if "cancer" in l and l != "no cancer" or "sarcoma" in l or "intraparenchymal" in l]
print("cancer records", len(cancer), "called cancer-free in another set", sum(c in conflict for c, _ in cancer))
groups, slides = defaultdict(set), defaultdict(set)
for c, l in big:
    if c not in h.source: continue
    src = next(iter(h.source[c]))
    if l in TYPES and src == "cancer hospital": groups[TYPES[l]].add(c)
    elif l == "no cancer": groups[src].add(c)
for c, l in cancer: groups["cancer"].add(c)
print({k: len(v) for k, v in groups.items()})
for k, v in groups.items(): slides[k] = {c.split("_")[0] for c in v}
for a in slides:
    print("slides", a, len(slides[a]), "shared with", {b: len(slides[a] & slides[b]) for b in slides if b != a})
for held in ("prostate", "bone_soft_tissue", "breast_ovary"):
    print("held out", held, len(groups[held]), "| other hospital controls for training", sum(len(groups[t]) for t in ("prostate", "bone_soft_tissue", "breast_ovary") if t != held))
