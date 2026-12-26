import numpy as np

import guard
import linking
import loader
import reproduction
from settings import DEVELOPMENT_SETS, SECONDARY

REFERENCE = "GSE211692"


def agreement(series, reference=REFERENCE):
    sets = {s: loader.load(s) for s in (series, reference)}
    common = sorted(set(sets[series][1]) & set(sets[reference][1]))
    records = {s: reproduction.records_of(s) for s in sets}
    row = {s: {records[s][g].chip: i for i, g in enumerate(gsm)} for s, (gsm, _, _) in sets.items()}
    shared = sorted(row[series].keys() & row[reference].keys())
    if not shared:
        return {"shared_chips": 0}
    a, b = (linking.standardised(np.asarray(values)[[row[s][c] for c in shared]][:, [probes.index(p) for p in common]])
            for s, (_, probes, values) in sets.items())
    r = (a * b).sum(1)
    return {"shared_chips": len(shared), "median_correlation": float(np.median(r)), "lowest_correlation": float(r.min())}


if __name__ == "__main__":
    result = {s: agreement(s) for s in DEVELOPMENT_SETS}
    guard.write_json(SECONDARY / "copy-agreement.json", {"reference": REFERENCE, "sets": result})
    for series, row in result.items():
        print(series, row)
