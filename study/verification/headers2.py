import gzip, json, re, sys, urllib.request
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; IDS = sys.argv[2:]
KEEP = ("!Sample_geo_accession","!Sample_title","!Sample_description","!Sample_supplementary_file","!Sample_source_name","!Sample_characteristics","!Sample_relation","!Sample_platform_id")
def look(f):
    g = f.split("-")[0]
    try:
        r = urllib.request.urlopen(f"https://ftp.ncbi.nlm.nih.gov/geo/series/{g[:-3]}nnn/{g}/matrix/{f}_series_matrix.txt.gz", timeout=45)
        rows = []
        with gzip.GzipFile(fileobj=r) as z:
            for raw in z:
                l = raw.decode("utf8", "replace").rstrip("\n")
                if l.startswith("!series_matrix_table_begin"): break
                if l.startswith(KEEP):
                    k, *v = l.split("\t"); rows.append([k, [x.strip().strip('"') for x in v]])
        json.dump(rows, open(f"{OUT}/{f}.json", "w"))
        n = max(len(v) for _, v in rows)
        codes = {}
        for k, v in rows:
            for i, x in enumerate(v):
                m = re.search(r"SH[0-9A-Z]{5}_Cell\d+", x)
                if m: codes[i] = m[0]
        return f"{f} n={n} chip={len(codes)} distinct_chip={len(set(codes.values()))}"
    except Exception as e:
        return f"{g} FAILED {type(e).__name__} {e}"
with ThreadPoolExecutor(6) as ex:
    for m in ex.map(look, IDS): print(m, flush=True)
