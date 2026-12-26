import collections, csv, glob, json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")

def load_series(path):
    rows = json.load(open(path))
    ids = next(v for k, v in rows if k == "!Sample_geo_accession")
    chip = {ids[i]: m[0] for _, v in rows for i, x in enumerate(v) if (m := CHIP.search(x))}
    assert len(chip) == len(ids), path
    return chip

def load_labels(name):
    with open(f"{HERE}/data/mirbit-lists/{name}") as f:
        return {r[0]: r[1] for r in list(csv.reader(f))[1:]}

series = {os.path.basename(p)[:-5]: load_series(p) for p in glob.glob(f"{HERE}/data/geo-metadata/*.json")}
gsm = {k: v for s in series.values() for k, v in s.items()}
clash = sum(s[k] != gsm[k] for s in series.values() for k in s)
print("GSM ids whose chip differs between series:", clash)

DEV = [g for g in series if g not in ("GSE211692", "GSE73002")]
TEN = DEV + ["GSE211692"]
raw = sum(len(series[g]) for g in TEN)
print("CR-miRNA ten sets: records", raw, "| distinct GSM", len({k for g in TEN for k in series[g]}),
      "| distinct chip", len({c for g in TEN for c in series[g].values()}), "| paper reports 38223")
dev = {c for g in DEV for c in series[g].values()}
ext = set(series["GSE211692"].values())
print("  external-set samples also in development sets:", len(ext & dev), "of", len(ext))

train = {gsm[k]: v for k, v in load_labels("meta_train_full.csv").items()}
train_gsm = set(load_labels("meta_train_full.csv"))
print("miRBiT training labels", collections.Counter(train.values()))
tests = ["GSE122497_metadatah", "GSE106817_metadatah", "GSE137140_metadatah", "GSE113740_metadatah", "GSE112264_metadatah",
         "GSE139031_metadatah", "GSE113486_noduplicate", "GSE164174_metadatah", "GSE73002_metadatafull"]
total = collections.Counter()
for t in tests:
    if "noduplicate" in t:
        keep = {r[0] for r in csv.reader(open(f"{HERE}/data/mirbit-lists/{t}.csv"))}
        lab = {k: v for k, v in load_labels("GSE113486_metadatah.csv").items() if k in keep}
    else:
        lab = load_labels(f"{t}.csv")
    seen = [k for k in lab if gsm[k] in train]
    same = sum(lab[k] == train[gsm[k]] for k in seen)
    row = dict(test=len(lab), seen=len(seen), same_gsm=sum(k in train_gsm for k in lab), same_label=same)
    print(" ", t, row); total.update(row)
    if t != "GSE73002_metadatafull": total.update(n8=len(lab), s8=len(seen))
print("miRBiT total", dict(total), "| share seen %.1f%%" % (100 * total["seen"] / total["test"]),
      "| without GSE73002 %d of %d = %.1f%%" % (total["s8"], total["n8"], 100 * total["s8"] / total["n8"]))
gone = set(series["GSE73002"]) - set(load_labels("GSE73002_metadatafull.csv"))
print("GSE73002 removed", len(gone), "| of these, GSM or chip in another set:",
      sum(any(k in series[g] for g in series if g != "GSE73002") for k in gone), sum(any(gsm[k] in series[g].values() for g in series if g != "GSE73002") for k in gone))
