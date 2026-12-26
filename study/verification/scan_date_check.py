import gzip, os, re, sys
from collections import defaultdict
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from mirbit_rules_check import RULES, SRC, probes
from mirbit_tiebreak_check import call
from concurrent.futures import ProcessPoolExecutor

def read(series):
    ids = probes(); val = {}; lab = {}; date = {}
    with gzip.open(f"{SRC}/{series}.gz", "rt", errors="replace") as f:
        for line in f:
            if line.startswith("!Sample_"):
                for i, x in enumerate(line.rstrip("\n").split("\t")[1:]):
                    if m := re.match(r'"?(?:disease state|disease status): *([^"]+)', x, re.I): lab[i] = m[1].strip()
                    if m := re.search(r"_(20\d{2})(\d\d)\d\d_\d{4}_", x): date[i] = f"{m[1]}-{m[2]}"
            elif line[0] != "!" and not line.startswith('"ID_REF"'):
                k, _, rest = line.partition("\t")
                if k.strip('"') in ids: val[ids[k.strip('"')]] = [float(x) for x in rest.rstrip("\n").split("\t")]
    return series, [(lab[i], date[i], call(tuple(val[a][i] > val[b][i] for a, b in RULES), (True,) * 3)) for i in lab if i in date]

if __name__ == "__main__":
    with ProcessPoolExecutor(2) as ex: data = dict(ex.map(read, ["GSE164174", "GSE112264"]))
    for s, rows in data.items():
        t = defaultdict(lambda: defaultdict(list))
        for l, d, c in rows:
            if re.match(r"non|neg", l, re.I): t[l][d].append(c)
        print(s)
        for l, by in t.items(): print("  ", l, {d: f"{sum(x)}/{len(x)}" for d, x in sorted(by.items())})
    a = [r for r in data["GSE164174"] if r[0] == "Non-cancer A"]; c = [r for r in data["GSE164174"] if r[0] == "Non-cancer C"]
    months = {r[1] for r in a} & {r[1] for r in c}
    for n, g in (("cancer hospital (A)", a), ("Yokohama clinic (C)", c)):
        x = [r[2] for r in g if r[1] in months]; print("same scan months", n, sum(x), "/", len(x))
