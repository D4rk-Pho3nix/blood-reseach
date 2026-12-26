import gzip, json, os, re, sys
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
import statistics as st
import hidden_label_check as h
import mirbit_rules_check as mb
HERE, SRC = os.path.dirname(os.path.abspath(__file__)), sys.argv[1]
NAMES = {"hsa-miR-1268b": "1268b", "hsa-miR-6075": "6075"}

def read(series):
    ids = {}
    for line in open(f"{HERE}/data/GPL21263.txt", errors="replace"):
        c = [x.strip() for x in line.rstrip("\n").split("\t")]
        for x in c[1:]:
            if x in NAMES: ids[c[0]] = NAMES[x]
    v = {}
    with gzip.open(f"{SRC}/{series}.gz", "rt", errors="replace") as f:
        for line in f:
            if line[0] in "!\n" or line.startswith('"ID_REF"'): continue
            k, _, rest = line.partition("\t")
            if k.strip('"') in ids: v[ids[k.strip('"')]] = [float(x) for x in rest.split("\t")]
    assert set(v) == {"1268b", "6075"}, (series, list(v))
    return series, [-3.56049 * a + 1.99039 * b + 16.7999 for a, b in zip(v["1268b"], v["6075"])]

if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: index = dict(ex.map(read, mb.SETS))
    for s in mb.SETS:
        groups = defaultdict(list)
        for (chip, label), x in zip(h.load(s), index[s]):
            hosp = next(iter(h.source[chip])) if chip in h.source else ""
            groups[(label, hosp if "ancer control" in label or label in ("non-Cancer",) else "")].append(x)
        print(s)
        for k, x in sorted(groups.items()): print(f"   {k}: called lung cancer {sum(i >= 0 for i in x)}/{len(x)}, mean index {st.mean(x):.2f}")
