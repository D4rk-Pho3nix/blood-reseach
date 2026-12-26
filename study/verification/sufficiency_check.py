import collections, csv, glob, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
CHIP = re.compile(r"SH[0-9A-Z]{5}_Cell\d+")
FIELD = re.compile(r"(?:disease state|disease status|patient diagnosis|disease/diagnosis|diagnosis): *(.+)", re.I)

def load(path):
    rows = json.load(open(path))
    chip, label = {}, {}
    for key, values in rows:
        for i, x in enumerate(values):
            if m := CHIP.search(x): chip[i] = m[0]
            if key.startswith("!Sample_char") and (m := FIELD.match(x)): label[i] = m[1].strip()
    return {c: label.get(i, "") for i, c in chip.items()}

main = {os.path.basename(p)[:-5]: load(p) for p in glob.glob(f"{HERE}/data/geo-metadata/*.json")}
extra = {os.path.basename(p)[:-5]: load(p) for p in glob.glob(f"{HERE}/data/extra-metadata/*.json")}
train = set(main["GSE211692"])
known = set().union(*main.values())
print("eleven sets: records", sum(map(len, main.values())), "distinct chips", len(known))
hospital = {c for c, l in main["GSE122497"].items() if l == "Non-cancer 1"} | {c for c, l in main["GSE164174"].items() if l == "Non-cancer A"}
outside = {c for c, l in main["GSE122497"].items() if l in ("Non-cancer 2", "Non-cancer 3")} | {c for c, l in main["GSE164174"].items() if l in ("Non-cancer B", "Non-cancer C")}
print("cancer-hospital controls, distinct", len(hospital), "| outside controls, distinct", len(outside), "| both", len(hospital & outside))
print("cancer-hospital controls already in miRBiT training", len(hospital & train))
for g, s in sorted(extra.items()):
    print(" ", g, len(s), "in miRBiT training", len(set(s) & train), "in the eleven sets", len(set(s) & known), collections.Counter(s.values()).most_common(5))
