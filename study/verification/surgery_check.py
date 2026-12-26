from collections import defaultdict
import hidden_label_check as h
SERIES = ("GSE137140", "GSE164174", "GSE122497", "GSE112264", "GSE211692", "GSE106817", "GSE113740", "GSE113486", "GSE139031")
groups, slides = defaultdict(set), defaultdict(set)
for chip, label in h.load("GSE137140"):
    src = next(iter(h.source[chip])) if chip in h.source else ""
    groups[label if "Lung" in label else f"control {src or 'unlinked'}"].add(chip)
for name, chips in groups.items():
    for c in chips: slides[name].add(c.split("_")[0])
post = slides["Lung cancer, post-operation"]
print("slides", {k: len(v) for k, v in slides.items()})
print("post-operation slides shared with", {k: len(post & v) for k, v in slides.items() if v is not post})
everyone = defaultdict(set)
for s in SERIES:
    for chip, label in h.load(s): everyone[chip.split("_")[0]].add((chip, label))
other = defaultdict(int)
for s in post:
    for chip, label in everyone[s]:
        if chip not in groups["Lung cancer, post-operation"]: other[label] += 1
print("other samples on post-operation slides, any dataset", dict(other))
ncc, out = slides["control cancer hospital"], slides["control Yokohama"]
pre = slides["Lung cancer, pre-operation"]
print("cancer-hospital control slides shared with pre-operation", len(ncc & pre), "of", len(ncc), "| Yokohama control slides shared with pre-operation", len(out & pre), "of", len(out), "| Yokohama with cancer-hospital controls", len(out & ncc))
print("slide prefixes", {k: sorted({s[:4] for s in v})[:12] for k, v in slides.items()})
