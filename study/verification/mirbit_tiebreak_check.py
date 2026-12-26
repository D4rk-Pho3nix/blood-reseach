import gzip, itertools, json, os, re, sys
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mirbit_rules_check import HERE, RULES, SETS, SRC, probes
import csv
PUBLISHED = {"GSE112264": 242, "GSE122497": 340, "GSE137140": 216, "GSE164174": 488}
CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")

def read(series):
    ids = probes(); values = {}; labels = {}; chips = {}; gsm = []
    with gzip.open(f"{SRC}/{series}.gz", "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_"):
                for i, x in enumerate(line.rstrip("\n").split("\t")[1:]):
                    if m := re.match(r'"?(?:disease state|disease status): *([^"]+)', x, re.I): labels[i] = m[1].strip()
                    if m := CHIP.search(x): chips[i] = m[0]
            elif line.startswith('"ID_REF"'): gsm = [x.strip('"') for x in line.rstrip("\n").split("\t")[1:]]
            elif line[0] != "!":
                k, _, rest = line.partition("\t")
                if k.strip('"') in ids: values[ids[k.strip('"')]] = [float(x) for x in rest.rstrip("\n").split("\t")]
    truth = {r[0]: r[1] for r in csv.reader(open(f"{HERE}/data/mirbit-lists/{series}_metadatah.csv"))}
    return series, [(labels[i], truth[g], chips[i], tuple(values[a][i] > values[b][i] for a, b in RULES)) for i, g in enumerate(gsm)]

def call(votes, ties):
    if sum(votes) != 2: return sum(votes) > 2
    other = tuple(i for i, v in enumerate(votes) if v)
    split = [(0, 1), (0, 2), (0, 3)]
    return ties[split.index(other)] if other in split else not ties[split.index(tuple(sorted(set(range(4)) - set(other))))]

if __name__ == "__main__":
    with ProcessPoolExecutor(4) as ex: data = dict(ex.map(read, SETS))
    best = None
    for ties in itertools.product((True, False), repeat=3):
        wrong = {s: sum(call(v, ties) != (t == "cancer") for _, t, _, v in rows) for s, rows in data.items()}
        ok = wrong == PUBLISHED
        print(ties, wrong, "MATCH" if ok else "")
        gap = sum(abs(wrong[s] - PUBLISHED[s]) for s in SETS)
        if best is None or gap < best[0]: best = (gap, ties)
    print("closest tie rule", best)
    ties = best[1]
    source, result = {}, {}
    for s, rows in data.items():
        for l, _, c, v in rows:
            result[c] = call(v, ties)
            if l in ("Non-cancer 1", "Non-cancer A", "Negative prostate biopsy"): source[c] = "cancer hospital"
            elif l in ("Non-cancer 2", "Non-cancer 3", "Non-cancer B", "Non-cancer C"): source.setdefault(c, "outside")
    for name in ("cancer hospital", "outside"):
        got = [result[c] for c, s in source.items() if s == name]
        print("distinct cancer-free,", name, sum(got), "/", len(got))
    lung = defaultdict(list)
    for l, _, c, v in data["GSE137140"]:
        lung[(l, source.get(c, "source unknown") if l.startswith("Non") else "")].append(call(v, ties))
    print("lung set", {k: f"{sum(x)}/{len(x)}" for k, x in lung.items()})
