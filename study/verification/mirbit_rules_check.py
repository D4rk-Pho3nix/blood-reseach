import csv, gzip, re, sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
import os
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = sys.argv[1]
RULES = [("4258", "4730"), ("663a", "1228-5p"), ("6787-5p", "6800-5p"), ("1469", "1268a")]
SETS = ["GSE112264", "GSE122497", "GSE137140", "GSE164174"]

def probes():
    want = {f"hsa-miR-{m}": m for pair in RULES for m in pair}
    found = {}
    for line in open(f"{HERE}/data/GPL21263.txt", errors="replace"):
        cells = line.rstrip("\n").split("\t")
        for c in cells[1:]:
            if c.strip() in want: found[cells[0].strip()] = want[c.strip()]
    return found

def read(series):
    ids = probes(); values = {}; labels = {}; gsm = []
    with gzip.open(f"{SRC}/{series}.gz", "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_characteristics"):
                for i, x in enumerate(line.rstrip("\n").split("\t")[1:]):
                    if m := re.match(r'"?(?:disease state|disease status): *([^"]+)', x, re.I): labels[i] = m[1].strip()
            elif line.startswith('"ID_REF"'): gsm = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line[0] != "!":
                k, _, rest = line.partition("\t")
                if k.strip('"') in ids: values[ids[k.strip('"')]] = [float(x) for x in rest.rstrip("\n").split("\t")]
    assert len(values) == 8, (series, sorted(values))
    votes = [sum(values[a][i] > values[b][i] for a, b in RULES) for i in range(len(gsm))]
    truth = {r[0]: r[1] for r in csv.reader(open(f"{HERE}/data/mirbit-lists/{series}_metadatah.csv"))}
    return series, [(labels.get(i, "?"), truth[g], v) for i, (g, v) in enumerate(zip(gsm, votes))]

if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex:
        for series, rows in ex.map(read, SETS):
            for cut in (2, 1):
                wrong = Counter(t for _, t, v in rows if (v > cut) != (t == "cancer"))
                print(series, len(rows), f"cancer if votes>{cut}: wrong", sum(wrong.values()), dict(wrong))
            groups = defaultdict(list)
            for l, _, v in rows: groups[l].append(v > 2)
            print("   called cancer:", {l: f"{sum(x)}/{len(x)}" for l, x in sorted(groups.items())})
