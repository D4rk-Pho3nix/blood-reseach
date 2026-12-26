import csv
import subprocess
import sys

import guard
import linking
import threshold
from settings import DATA, ROOT, SECONDARY

PAIR = ("GSE113486", "GSE139031")
FOLDER = DATA / "doppelgangr"


def export():
    for series, gsm, values in linking.load_common(PAIR):
        with open(FOLDER / f"{series}.csv", "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(["probe", *gsm])
            writer.writerows([f"p{i}", *map(str, column)] for i, column in enumerate(values.T))


def found_pairs():
    with open(FOLDER / "found.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    names = [[row[c].split(":")[-1] for c in ("sample1", "sample2")] for row in rows if row["expr.doppel"].upper() == "TRUE"]
    return {frozenset(n) for n in names}


def score():
    codes = [threshold.chip_codes(s) for s in PAIR]
    truth = {frozenset((a, b)) for a, chip in codes[0].items() for b, other in codes[1].items() if chip == other}
    found = {p for p in found_pairs() if len(p & codes[0].keys()) == 1 and len(p & codes[1].keys()) == 1}
    return threshold.scores(found, truth)


def report(value):
    path = SECONDARY / "linking.json"
    guard.write_json(path, {**guard.read_json(path), "doppelgangR": value})


if __name__ == "__main__":
    export()
    try:
        subprocess.run([ROOT / ".r/env/bin/Rscript", "--vanilla", ROOT / "experiment/doppelgangr.R", FOLDER], check=True, timeout=int(sys.argv[1]))
        report({"pair": " x ".join(PAIR), **score()})
    except (subprocess.TimeoutExpired, subprocess.CalledProcessError) as error:
        report({"status": "not run", "reason": f"{type(error).__name__} on {' x '.join(PAIR)} within the 2-hour limit"})
