import gzip,sys,numpy as np
src,out,g=sys.argv[1:]; on=False; rows=[]
with gzip.open(f"{src}/{g}.gz","rt",errors="replace") as f:
    for l in f:
        if l.startswith("!series_matrix_table_begin"): on=True; next(f); continue
        if l.startswith("!series_matrix_table_end"): break
        if on:
            k,*v=l.rstrip("\n").split("\t"); rows.append((k.strip('"'),np.array([x.strip('"') or "nan" for x in v],dtype=np.float32)))
rows.sort(key=lambda r:r[0]); np.save(f"{out}/m_{g}.npy",np.vstack([r[1] for r in rows]).T)
