import gzip, json, re, sys, hashlib
import numpy as np
src, out, g = sys.argv[1:]
codes, gsm, rows, on = {}, [], [], False
with gzip.open(f"{src}/{g}.gz", "rt", errors="replace") as f:
    for l in f:
        if l.startswith("!series_matrix_table_begin"): on = True; continue
        if l.startswith("!series_matrix_table_end"): break
        if on:
            k, *v = l.rstrip("\n").split("\t")
            if k.strip('"') == "ID_REF": gsm = [x.strip('"') for x in v]
            else: rows.append((k.strip('"'), np.array([x.strip('"') or "nan" for x in v], dtype=float)))
        elif l.startswith("!Sample_"):
            for i, x in enumerate(l.rstrip("\n").split("\t")[1:]):
                m = re.search(r"SH[0-9A-Z]{5}_Cell\d+", x)
                if m: codes[i] = m[0]
rows.sort(key=lambda r: r[0])
M = np.round(np.vstack([r[1] for r in rows]), 2).T
json.dump({"probes": len(rows), "gsm": gsm, "chip": [codes.get(i) for i in range(len(gsm))], "hash": [hashlib.md5(x.tobytes()).hexdigest() for x in np.ascontiguousarray(M)]}, open(f"{out}/prof_{g}.json", "w"))
print(g, M.shape)
