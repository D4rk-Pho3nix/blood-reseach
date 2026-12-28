from typing import NamedTuple

import crossroute
import guard
import multimodel
import published
from settings import HELD_OUT, PAPER, SECONDARY

MARK = "<!-- audit tables, written by experiment/tables.py -->"
SOURCES = {"cancer hospital": "Cancer hospital", "Yokohama": "Yokohama clinic", "geriatrics": "Geriatrics centre", "unknown": "Source not stated"}


THREE = ("oesophagus", "liver", "stomach")
EXTERNAL = {"mirbit": "miRBiT (primary)", "lung": "Lung 2020", "p804": "Four-microRNA model (rebuilt)", "pair_classifier": "Own pair classifier",
            "mixed_controls__fixed": "Mixed controls, attempt 1", "mixed_controls__learned": "Mixed controls, attempt 2", "outside_only__fixed": "Outside only, attempt 1",
            "outside_only__learned": "Outside only, attempt 2", "hospital_only__fixed": "Hospital only, attempt 1", "hospital_only__learned": "Hospital only, attempt 2"}


class Dataset(NamedTuple):
    series: str
    paper: str
    groups: str
    storage: str
    normalisation: str
    use: str


CONTROLS = "internal controls"
BIOBANK = "cancers -20 °C; hospital controls -20 °C; outside controls -80 °C"
DATASETS = (
    Dataset("GSE211692", "p009, p856", "9,921 / 6,245 / 24", "biobank and outside samples differ; temperatures in the papers below", CONTROLS, "audit, training, miRBiT training set, reverse test"),
    Dataset("GSE122497", "p837, p857", "566 / 4,965 / 0", BIOBANK, CONTROLS, "audit, oesophagus index"),
    Dataset("GSE113486", "p838, p858", "872 / 100 / 0", "cancers -20 °C; outside controls -80 °C", CONTROLS, "audit, bladder index"),
    Dataset("GSE113740", "p824, p859", "645 / 1,033 / 139", BIOBANK + "; cancers one week at 4 °C first; liver disease patients of Osaka -80 °C", CONTROLS, "audit, liver index"),
    Dataset("GSE164174", "p797, p860", "1,517 / 1,417 / 0", BIOBANK, CONTROLS, "audit, stomach index"),
    Dataset("GSE139031", "p841, p861", "240 / 314 / 26", BIOBANK, CONTROLS, "audit, brain index"),
    Dataset("GSE106817", "p839, p862", "1,179 / 2,788 / 79", BIOBANK + "; biobank serum one week at 4 °C first", CONTROLS, "audit, ovary index"),
    Dataset("GSE137140", "p793, p863", "1,746 / 2,178 / 0", "all -20 °C; conflicts with the papers above, see text", CONTROLS, "audit, lung index"),
    Dataset("GSE112264", "p850, p864", "1,309 / 282 / 0", "cancers -20 °C; outside controls -80 °C", CONTROLS, "audit"),
    Dataset("GSE73002", "p835, p865", "1,280 / 2,833 / 0", "breast cancer: 74 at -80 °C, 1,206 at -20 °C; benign breast disease -20 °C; other patients -80 °C", CONTROLS, "one hospital, two routes"),
    Dataset("GSE59856", "p836, p866", "400 / 171 / 0", "all -80 °C, serum within a day", "quantile", "second campus, reverse test"),
    Dataset("GSE201359", "p814, p867", "128 / 50 / 0", "all -80 °C, serum at once, at most 5 months", CONTROLS, "external hospitals"),
)
TYPES = {"prostate": "Prostate", "bone_soft_tissue": "Bone and soft tissue", "breast_ovary": "Breast and ovary"}


def cell(r):
    low, high = (f"{100 * q:.1f}" for q in r["interval"])
    return f"{r['called_cancer']}/{r['total']} ({100 * r['called_cancer'] / r['total']:.1f}%; {low} to {high}%)"


def table(title, header, rows):
    line = lambda cells: "| " + " | ".join(map(str, cells)) + " |"
    return "\n".join([f"### {title}", "", line(header), line(["---"] * len(header)), *map(line, rows)])


def spread(value, interval, digits=2):
    return f"{value:.{digits}f} ({interval[0]:.{digits}f} to {interval[1]:.{digits}f})"


def percent(r):
    low, high = (100 * q for q in r["interval"])
    return f"{100 * r['sensitivity']:.1f}% ({low:.1f} to {high:.1f}%)"


def read(name):
    return guard.read_json(SECONDARY / f"{name}.json")


def source_table():
    audit, models = read("audit"), read("multi-model")
    names = {"mirbit": "miRBiT", "lung": "Lung 2020", "p804": "Four-microRNA model (rebuilt)"}
    rows = [[label, *(cell(audit[key]["rates"]["sources"][s]) for s in ("cancer hospital", "Yokohama", "geriatrics"))] for key, label in names.items()]
    more = [[name.capitalize(), cell(m["gse211692"]["benign_minus20"]), cell(m["gse211692"]["outside_minus80"])] for name, m in models.items()]
    return [table("Cancer-free samples called cancer, by source", ["Model", "Cancer hospital", "Yokohama clinic", "Geriatrics centre"], rows),
            table("Cancer-free samples of GSE211692 called cancer, by storage route", ["Model", "Cancer hospital, -20 C route", "Outside, -80 C route"], more)]


def storage_table():
    models, robust, kojima, shimomura = read("multi-model"), read("robustness"), read("storage-kojima"), read("storage-shimomura")
    breast, groups = robust["breast 2016"]["GSE73002"], shimomura["groups"]
    rows = []
    for name in ("oesophagus", "liver", "stomach", "bladder"):
        cold, own = models[name]["minus80"], models[name]["gse211692"]["own_cancer_minus20"]
        rows.append([name.capitalize(), cell(own), cell(cold["cancers"]), cell(cold["cancer_free"]), spread(cold["auc"]["auc"], cold["auc"]["interval"]),
                     percent(robust["minus80"][name]["at 95% specificity"])])
    within = [["miRBiT", *(cell(groups[g]["mirbit"]) for g in ("breast_cancer_minus20", "breast_cancer_minus80", "benign_breast_minus20", "prostate_disease_minus80"))],
              ["Breast 2016", *(cell(breast[g]) for g in ("breast cancer, -20 C (test)", "breast cancer, -80 C (training)", "benign breast disease, -20 C", "prostate disease, -80 C"))]]
    east = [["All cancers", cell(kojima["all_cancers"]["mirbit"])], *([d.capitalize(), cell(r["mirbit"])] for d, r in kojima["by_disease"].items())]
    return [table("Single-cancer models on cancers of the two storage routes", ["Model", "Cancers found, -20 C route", "Cancers found, -80 C route", "Cancer-free called cancer, -80 C route",
                                                                               "AUC, -80 C route", "Sensitivity at 95% specificity, -80 C route"], rows),
            table("GSE73002, samples called cancer by storage route", ["Model", "Breast cancer, -20 C", "Breast cancer, -80 C", "Benign breast, -20 C", "Prostate disease, -80 C"], within),
            table("miRBiT on GSE59856, all stored at -80 C", ["Group", "Called cancer"], east)]


def reproduction_table():
    rows = [[name.capitalize(), m["reproduction"]["cancers"], m["reproduction"]["free"], *(" / ".join(f"{v:.3f}" for v in m["reproduction"][k]) for k in ("published", "own"))]
            for name, m in read("multi-model").items()]
    lung = read("reproduction")["lung"]
    rows.append(["Lung 2020", "", "", *(f"{lung[k]['sensitivity']:.3f} / {lung[k]['specificity']:.3f}" for k in ("published", "own"))])
    return [table("Printed formulas applied to their own datasets, sensitivity / specificity", ["Model", "Cancers", "Others", "Published", "Ours"], rows)]


def training_table():
    first, second = read("bootstrap"), read("retune-a-intervals")
    return [table("Gain in balanced accuracy, mixed controls minus outside only", ["Unseen benign type", "Attempt 1, fixed cut-off", "Attempt 2, learned cut-off"],
                  [[TYPES[h], spread(first[h]["difference"], first[h]["interval"], 3), spread(second[h]["mixed_minus_outside"]["difference"], second[h]["mixed_minus_outside"]["interval"], 3)] for h in HELD_OUT])]


def shortcut_table():
    rows = []
    for name, r in read("gaudit")["GSE211692"].items():
        number = lambda part: "not defined" if r[part] is None else f"{r[part]['adjusted_mutual_information']:.3f}"
        rows.append([name.capitalize(), number("utility"), number("cancer_free"), number("cancer")])
    return [table("Shortcut risk of three attributes in GSE211692", ["Attribute", "Utility", "Detectability, cancer-free", "Detectability, cancer"], rows)]


def dataset_table():
    shares = read("accounting")["datasets"]
    rows = [[f"{d.series} [{d.paper}]", f"{shares[d.series]['samples']:,}", d.groups, d.storage, d.normalisation, f"{shares[d.series]['blank_percent']:.2f}", d.use] for d in DATASETS]
    return [table("Datasets of the study", ["Series", "Samples", "Cancer / cancer-free / other", "Storage stated in the source paper", "Normalisation", "Blank values, %", "Use"], rows)]


def accounting_table():
    s = read("accounting")["samples"]
    steps = [("Records with a cancer-free label in the sample map", s["with_a_cancer_free_label"]), ("Removed: no chip code", -s["without_chip_code"]),
             ("Removed: also labelled cancer or mixed", -s["also_cancer_or_mixed_label"]), ("Removed: only in series outside the audit", -s["only_in_series_outside_the_audit"]),
             ("Samples in the source audit", s["audited"])]
    if sum(n for _, n in steps[:-1]) != s["audited"]:
        raise ValueError("the steps do not add up")
    sources = [(f"of these: {SOURCES[k]}", s["audited_by_source"][k]) for k in SOURCES]
    compare = [[SOURCES[h], r["audit"], r["audit_only_not_in_GSE211692"], r["experiment_only"], r["experiment"]] for h, r in s["audit_against_experiment"].items()]
    return [table("From the sample map to the audited samples", ["Step", "Samples"], [[label, f"{n:,}"] for label, n in [*steps, *sources]]),
            table("Cancer-free samples in the source audit and in the training experiment", ["Source", "Source audit", "Only in the audit: not in GSE211692", "Only in the experiment", "Training experiment"], compare)]


def blank_table():
    rows = [[name.replace("-80 C", "-80 °C").replace("-20 C", "-20 °C"), cell(r["complete"]), r["complete"]["left_out_blank"], cell(r["blanks_against_our_claim"])] for name, r in read("accounting")["blanks"].items()]
    return [table("Samples without a result because of blank values", ["Model and group", "Complete samples called cancer", "Left out", "Blanks counted against our claim"], rows)]


def overlap_table():
    data = read("figure-data")["one_hospital"]
    rows = [[f"Breast cancer, {period}, {route[:3]} °C", r["miRBiT"]["total"] + r["miRBiT"]["left_out_blank"], r["also_in_GSE211692"], cell(r["miRBiT"]), cell(r["Breast 2016"])]
            for period in ("all", "May 2015", "8 May 2015") for route, r in data[period].items()]
    return [table("GSE73002 by scan period, with the overlap with the training collection of miRBiT", ["Group", "Samples", "Also in GSE211692", "miRBiT", "Breast 2016"], rows)]


def external_table():
    rows = []
    for key, label in EXTERNAL.items():
        r = read("final-test")["models"][key]
        rows.append([label, *(cell(r[g]) for g in ("yokohama_cancers", "kanagawa_cancers", "yokohama_controls")), sum(r["undetected_values"].values())])
    return [table("All entries of the external test on GSE201359", ["Model", "Cancers, Yokohama", "Cancers, Kanagawa", "Controls, Yokohama", "Blank values in the inputs"], rows)]


def normalisation_table():
    data = read("normalisation")
    forward = [[n.capitalize(), *(cell(data["distribution"][n]["forward"][g]) for g in ("cancers", "cancer_hospital", "outside"))] for n in THREE]
    reverse = [[n.capitalize(), *(cell(data["distribution"][n]["reverse"][g]) for g in ("cancers", "healthy"))] for n in THREE]
    slides = [[n if " " in n else n.capitalize(), f"{r['slides_with_a_call']['called_cancer']} of {r['slides_with_a_call']['total']}", f"{100 * r['slides_with_a_call']['interval'][1]:.1f}%",
               " to ".join(f"{q:.2f}" for q in r["auc"]["interval"]) if "auc" in r else "not computed"] for n, r in data["slides"].items()]
    return [table("GSE211692 with the value distribution of GSE59856", ["Index", "Cancers found, -20 C route", "Cancer hospital, cancer-free", "Outside controls"], forward),
            table("GSE59856 with the value distribution of GSE211692", ["Index", "Cancers found, -80 C route", "Healthy volunteers called cancer"], reverse),
            table("Results counted by chip slide, -80 C route", ["Model", "Slides with a detected cancer", "Upper 95% limit", "AUC interval, whole slides drawn"], slides)]


def counter_tables():
    data = read("counter")
    rows = [[n if n == "miRBiT" else n.capitalize(), *(cell(r[k]) for k in ("all", "hepatitis", "cirrhosis"))] for n, r in data["liver_disease"].items()]
    pair = lambda two: f"{two[0]:.2f} / {two[1]:.2f}"
    side = lambda two: "higher" if two[0] > two[1] else "lower"
    genes = [[m, f"{r['weight']:g}", pair(r["GSE113486"]), side(r["GSE113486"]), pair(r["GSE201359"]), side(r["GSE201359"])] for m, r in data["bladder_direction"]["microRNAs"].items()]
    return [table("Liver disease patients of GSE113740 called cancer", ["Model", "All", "Chronic hepatitis", "Cirrhosis"], rows),
            table("Direction of the microRNAs of the bladder index", ["microRNA", "Weight", "Own data, cancer / free", "In cancer", "GSE201359, cancer / free", "In cancer"], genes)]


def points(gap):
    low, high = (100 * q for q in gap["interval"])
    return f"{100 * gap['difference']:.1f} ({low:.1f} to {high:.1f})"


def crossroute_tables():
    data = read("crossroute")
    back, marker, ages, gaps = (data[k] for k in ("reverse", "haemolysis", "age_and_sex", "gaps"))
    names = {"pancreatic cancer": "Pancreatic cancer", "biliary tract cancer": "Biliary tract cancer"}
    main = [[label, cell(back["minus80"][k]), cell(back["minus20"][k]), points(gaps[k]), cell(back["minus20_mapped"][k])] for k, label in names.items()]
    sizes = [[n, *(cell(r[route][k]) for route in ("minus80", "minus20") for k in names), cell(r["cancer_free"]["benign_minus20"]), cell(r["cancer_free"]["outside_minus80"])]
             for n, r in back["all_printed_formulas"].items()]
    stage = [["not stated" if s == "NA" else s, *(cell(back["minus20_by_stage"][k][s]) for k in names)] for s in ("1", "2", "3", "4", "NA")]
    short = lambda r: "unknown" if r is None else f"{r['called_cancer']}/{r['total']}"
    columns = [(n, route) for n, parts in ages.items() for route in parts]
    people = [[g.capitalize(), *(short(ages[n][route][g]) for n, route in columns)] for g in next(iter(ages["oesophagus"].values()))]
    spans = [[label, f"{marker[k]['range'][0]:.2f} to {marker[k]['range'][1]:.2f}", cell(marker[k]["-20 C"]), cell(marker[k]["-80 C"])]
             for k, label in (("full range", "Full range of both routes"), ("percentiles 5 to 95", "5th to 95th percentiles of both routes"))]
    parts = [[p, f"{r['weight']:g}", f"{r['change']:.2f}", f"{r['effect']:.2f}"] for p, r in data["stomach"].items()]
    return [table("Pancreatic and biliary index on cancers of the two storage routes", ["Cancer", "Own data, -80 C route", "GSE211692, -20 C route", "Gap in points (95% interval)", "-20 C route, value distribution of GSE59856"], main),
            table("All printed formulas of the pancreatic and biliary study", ["Formula", "Pancreatic, -80 C", "Biliary, -80 C", "Pancreatic, -20 C", "Biliary, -20 C", "Cancer hospital, cancer-free, -20 C", "Outside controls, -80 C"], sizes),
            table("Pancreatic and biliary index by stage, -20 C route", ["Stage", *names.values()], stage),
            table("Gap in sensitivity between storage routes", ["Model", "Gap in points (95% interval)"], [[n if n.startswith("miRBiT") else n.capitalize(), points(g)] for n, g in gaps.items()]),
            table("miRBiT calls where both routes share the haemolysis marker level, GSE73002", ["Shared level", "Marker, log2", "-20 C route", "-80 C route"], spans),
            table("Cancers found by age and sex", ["Group", *(f"{n.capitalize()}, {route}" for n, route in columns)], people),
            table("Change of the stomach index between storage routes", ["microRNA", "Weight", "Mean change, log2", "Effect on the index"], parts)]


def formula_table():
    signed = lambda weights: " ".join(f"{'-' if w < 0 else '+'} {abs(w):g} {name.replace('hsa-', '')}" for name, w in weights.items())
    entries = [(n.capitalize(), m.weights, m.constant) for n, m in multimodel.MODELS.items()] + [("Lung 2020", published.LUNG_WEIGHTS, published.LUNG_CONSTANT), ("Pancreatic and biliary", *crossroute.PRINTED["4"])]
    rules = "; ".join(f"{a} > {b}".replace("hsa-", "") for a, b in published.MIRBIT_RULES)
    return [table("Printed formulas used without change", ["Model", "Index, log2 values", "Constant", "Called cancer if"],
                  [*([n, signed(w), f"{c:.10g}", "index of 0 or more"] for n, w, c in entries), ["miRBiT", f"votes: {rules}", "none", "3 or 4 votes, or 2 votes including the first"]])]


def store(path, text):
    path.write_text(path.read_text().split(MARK)[0].rstrip() + f"\n\n{MARK}\n\n{text}\n")


if __name__ == "__main__":
    store(PAPER / "tables.md", "\n\n".join([*dataset_table(), *accounting_table(), *blank_table(), *overlap_table(), *external_table(), *normalisation_table(), *counter_tables(), *crossroute_tables(), *formula_table(), *reproduction_table(), *source_table(), *storage_table(), *training_table(), *shortcut_table()]))
