import numpy as np

import guard
import secondary
import tables
from settings import HELD_OUT, PAPER, UNITS

ARMS = ("mixed_controls", "outside_only", "hospital_only")
VARIANTS = {"boosting": "Gradient boosting", "forest": "Random forest", "groupdro": "Group-robust logistic regression", "coral": "Correlation alignment", "top211": "211 most expressed microRNAs",
            "rank": "Ranks within a sample", "quantile": "Quantile normalised", "filter_rank": "211 microRNAs, ranks", "agesex": "Control: age and sex only", "shuffled": "Control: shuffled labels"}
TESTED = {"oesophagus": 2, "bladder": 2, "liver": 2, "stomach": 2, "miRBiT": 1}
SHORT = {"pancreatic cancer": "Pancreatic", "biliary tract cancer": "Biliary", "colorectal cancer": "Colorectal", "gastric cancer": "Stomach", "esophageal squamous cell cancer": "Oesophagus",
         "hepatocellular cancer": "Liver"}
COMPARED = {"all benign patients": "Benign patients, all", "benign, women": "Benign patients, women", "benign, breast or ovary disease": "Benign breast or ovary disease", "outside controls": "Outside controls, -80 C"}


def capital(name):
    return name if name.startswith("miRBiT") else name[0].upper() + name[1:]


def short(r):
    return f"{r['called_cancer']}/{r['total']} ({100 * r['called_cancer'] / r['total']:.0f}%)"


def area(r):
    return tables.spread(r["auc"]["auc"], r["auc"]["interval"])


def breast(data, own_release):
    called = [[capital(k), tables.cell(r)] for k, r in data["called"].items()]
    ranked = [[label, area(data["breast cancer against"][k]), tables.percent(data["breast cancer against"][k]["at 95% specificity"])] for k, label in COMPARED.items()]
    ranked += [["GSE73002, release 20: benign breast disease, -20 C", area(own_release), tables.percent(own_release["at 95% specificity"])]]
    return [tables.table("Breast index in GSE211692, called cancer by group", ["Group", "Called cancer"], called),
            tables.table("Breast index, breast cancer of the -20 C route against cancer-free groups", ["Compared with", "AUC", "Sensitivity at 95% specificity"], ranked)]


def release(data):
    rows = [[capital(n), tables.cell(r["equal"]), r["called_release_20"], r["called_release_21"], "votes" if r["median_shift"] is None else f"{r['median_shift']:.2f}"] for n, r in data["models"].items()]
    return [tables.table("The same chips under two array releases", ["Model", "Equal calls", "Called cancer, release 20", "Called cancer, release 21", "Median shift of the index"], rows)]


def scans(data):
    month = lambda p: f"{p[:4]}-{p[4:]}" if len(p) == 6 else p
    groups = {**{f"miRBiT, {k}": v for k, v in data["miRBiT by year"].items()}, "miRBiT, breast cancers not used for training, GSE73002": data["miRBiT, GSE73002 -20 C, not in training"],
              **{f"{capital(n)} index, own cancers": v for n, v in data["indices by month"].items()}}
    return [tables.table("Calls by scan period inside one storage route", ["Model and group", "Scanned", "Called cancer"], [[g, month(p), tables.cell(r)] for g, v in groups.items() for p, r in v.items()])]


def across(data):
    pair = lambda r: f"{short(r['-20 C'])} against {short(r['-80 C'])}"
    return [tables.table("Every index on six cancer types of both storage routes", ["Index", *SHORT.values()], [[capital(n), *(pair(v[k]) for k in SHORT)] for n, v in data.items()])]


def ranking(inside, back, types):
    row = lambda name, r: [name, area(r), tables.percent(r["at 95% specificity"]), tables.cell(r["free"])]
    rows = [row(f"{capital(n)}: own cancer against benign patients, -20 C route", r) for n, r in inside.items()]
    return [tables.table("Ranking inside a storage route and in the reverse test", ["Comparison", "AUC", "Sensitivity at 95% specificity", "Comparison group called cancer"],
                         rows + [row(f"Pancreatic and biliary, {SHORT[k].lower()}: {where}", r) for k, v in back.items() for where, r in v.items()]
                         + [row(f"Pancreatic and biliary, both own types against four other cancer types, {route} route", r) for route, r in types.items()])]


def transfer(data):
    rows = []
    for name, r in data.items():
        arm, version = name.split(", ", 1)
        rows += [[f"`{arm}`", version, cut, tables.cell(r[cut]["cancers"]), tables.cell(r[cut]["healthy"]), area(r)] for cut in ("fixed", "learned")]
    return [tables.table("Models of the training experiment on GSE59856", ["Training arm", "Values", "Cut-off", "Cancers called", "Volunteers called", "AUC"], rows)]


def marker(data):
    rows = [[SHORT.get(n, capital(n)) + (" (reverse test)" if n in SHORT else ""), " / ".join(f"{m:.2f}" for m in r["median"]), f"{r['range'][0]:.2f} to {r['range'][1]:.2f}", tables.cell(r["-20 C"]),
             tables.cell(r["-80 C"]), tables.points(r["gap"])] for n, r in data.items() if "gap" in r]
    return [tables.table("Cancers found where both routes share the haemolysis marker level", ["Index", "Median marker, -20 C / -80 C", "Shared level", "-20 C route", "-80 C route", "Gap in points (95% interval)"], rows)]


def side_models():
    runs = lambda folder, arm, held: np.mean(guard.read_json(PAPER / folder / f"{arm}.json")["runs"][held]["balanced_accuracy"])
    value = lambda r, part: f"{r[part]['mean']:.2f}" if part in r else "none"
    logistic = secondary.summary("logistic")
    main = [[label, *(" / ".join(f"{runs(folder, a, h):.2f}" for a in ARMS) for h in HELD_OUT), *(" / ".join(value(logistic[a][h], "auc") for a in ARMS) for h in HELD_OUT)] for label, folder in (("Attempt 1", "attempt-1/results"), ("Attempt 2, learned cut-off", "results"))]
    rows = [[label, *(" / ".join(value(tables.read(n)["arms"][a][h], part) for a in ARMS) for part in ("balanced_accuracy", "auc") for h in HELD_OUT)] for n, label in VARIANTS.items()]
    shares = tables.read("share")["arms"]
    rows += [[f"Hospital controls {a[5:]}% of the controls", *(value(shares[a][h], part) for part in ("balanced_accuracy", "auc") for h in HELD_OUT)] for a in shares]
    best = tables.read("cutoff-ceiling")["held_out_types"]
    ceiling = [["Best possible cut-off, uses test labels", *(" / ".join(f"{best[h][a]:.2f}" for a in ARMS) for h in HELD_OUT), *["not applicable"] * 3]]
    header = ["Variant", *(f"{part}, {tables.TYPES[h].lower()}" for part in ("Balanced accuracy", "AUC") for h in HELD_OUT)]
    return [tables.table("Side models and controls of the training experiment", header, main + rows + ceiling)]


def stage(data):
    groups = {"0": "0", "1": "1", "2": "2", "3": "3", "4": "4", "NA": "not stated"}
    return [tables.table("Own cancers found by stage, -20 C route", ["Stage", *(capital(n) for n in data)], [[label, *(short(v[s]) if s in v else "none" for v in data.values())] for s, label in groups.items()])]


def widest(groups, count):
    return sorted(groups.items(), key=lambda g: -g[1]["range"]["difference"])[:count]


def routed(group):
    return f"{capital(group)}, {'-80 C' if group == 'outside controls' else '-20 C'}"


def swings(data, reverse):
    month = lambda m: f"{m[:4]}-{m[4:]}"
    rows, months = [], []
    for name, groups in data.items():
        group, r = widest(groups, 1)[0]
        ends = [f"{month(m)}: {short(v)}" for m, v in (r["range"]["lowest"], r["range"]["highest"])]
        rows.append([capital(name), len(groups), *(sum(g["range"]["difference"] > limit for g in groups.values()) for limit in (0.2, 0.5)), routed(group), *ends])
        if name in TESTED:
            months += [[capital(name), routed(g), month(m), tables.cell(v)] for g, x in widest(groups, TESTED[name]) for m, v in x["by_month"].items()]
    months += [["Pancreatic and biliary", routed(g), month(m), tables.cell(v)] for g, x in reverse.items() for m, v in x.items()]
    return [tables.table("Range of calls between scan months, without the samples that built the index",
                         ["Model", "Groups", "Difference above 20 points", "Above 50 points", "Group of largest difference", "Lowest month", "Highest month"], rows),
            tables.table("Calls by scan month in the groups of largest difference", ["Model", "Group", "Scanned", "Called cancer"], months)]


def same_month(data):
    rows = [[capital(n), f"{k[:4]}-{k[4:]}", area(r), short(r["own"]), short(r["other"])] for n, v in data.items() for k, r in v["against"].items()]
    return [tables.table("Own cancers against other samples of the same scan month", ["Index", "Month and comparison group", "AUC", "Own cancers called", "Others called"], rows)]


def one_hospital(data):
    level = lambda n, r: "votes" if n == "miRBiT" else " / ".join(f"{m:.2f}" for m in r["median"])
    rows = [[capital(n), p, tables.cell(r["-20 C"]), tables.cell(r["-80 C"]), level(n, r), f"{r['auc_of_route']:.2f}"] for n, v in data.items() for p, r in v.items()]
    return [tables.table("All models on breast cancers of one hospital by storage route", ["Model", "Period", "-20 C route", "-80 C route", "Median index, -20 C / -80 C", "AUC of route"], rows)]


def surgery(data, late):
    middle = lambda n, v: "votes" if n == "miRBiT" else f"{v['before']['median']:.2f} / {v['after']['median']:.2f}"
    before = [[capital(n), tables.cell(v["before"]), tables.cell(v["after"]), middle(n, v)] for n, v in {**data["surgery"]["calls"], **late}.items()]
    second = [[capital(n), *(f"{tables.cell(r)} [{r['left_out_blank']}]" for r in v.values())] for n, v in data["GSE201359"].items()]
    split = lambda k: (k, "") if ", " not in k else k.rsplit(", ", 1)
    months = [["Urothelial cancer, GSE201359, -80 C", f"{m[:4]}-{m[4:]}", tables.cell(r)] for m, r in data["bladder_by_month"]["GSE201359"].items()]
    months += [[f"{capital(split(k)[0])}, GSE211692, -20 C", f"{split(k)[1][:4]}-{split(k)[1][4:]}", tables.cell(r)] for k, r in data["bladder_by_month"]["GSE211692, 2017 and 2018"].items()]
    return [tables.table("Calls before and after lung cancer surgery", ["Model", "Before surgery called cancer", "After surgery called cancer", "Median index, before / after"], before),
            tables.table("Every model on GSE201359", ["Model", "Urothelial cancers", "Healthy volunteers", "Patients with diabetes"], second),
            tables.table("Bladder index by scan month", ["Group", "Scanned", "Called cancer"], months)]


def together(rates):
    called, total = (sum(r[k] for r in rates) for k in ("called_cancer", "total"))
    return short({"called_cancer": called, "total": total})


def between(months):
    areas = [r["auc_of_route"]["auc"] for r in months.values()]
    return f"{min(areas):.2f} to {max(areas):.2f} ({len(areas)})" if areas else "none"


def same_months(data, late):
    share = lambda r: 100 * r["called_cancer"] / r["total"]
    rows, months = [], {}
    for name, parts in data["routes"].items():
        for part in ("benign patients", "other cancers"):
            full, new = parts[part]["all"], parts[part]["without the own series"]
            outside = [share(r["-80 C"]) for r in full.values()]
            rows.append([capital(name), capital(part), *(together([r[route] for r in full.values()]) for route in ("-20 C", "-80 C")), f"{min(outside):.0f} to {max(outside):.0f}%", between(full), between(new)])
            if name in TESTED:
                for m, r in full.items():
                    fraction = lambda v: f"{v['called_cancer']}/{v['total']}"
                    months.setdefault((part, m), {})[name] = f"{fraction(r['-20 C'])}, {fraction(r['-80 C'])}; {r['auc_of_route']['auc']:.2f}"
    for name, parts in late.items():
        full, new = parts["all"], parts["without the own series"]
        outside = [share(r["-80 C"]) for r in full.values()]
        rows.append([capital(name), "Benign patients", *(together([r[route] for r in full.values()]) for route in ("-20 C", "-80 C")), f"{min(outside):.0f} to {max(outside):.0f}%", between(full), between(new)])
    direction = [["[p055]", m, area({"auc": r["GSE201359"]}), "not counted", area({"auc": r["GSE211692"]})] for m, r in data["markers"].items()]
    moved = tables.read("published-transfers")
    direction += [[source, m, *(area({"auc": r[k]}) for k in (next(iter(r)), "GSE211692, benign patients, -20 C", "GSE211692, outside controls"))] for source, group in (("[p001]", "pancreatic model"), ("[p799]", "breast panel")) for m, r in moved[group].items()]
    return [tables.table("Both storage routes in the same scan months", ["Model", "Group of the -20 C route", "Called, -20 C route", "Outside controls called, -80 C route", "Outside controls, range over months",
                                                                            "AUC of route, range (months)", "AUC without the own series"], rows),
            tables.table("Both storage routes by scan month", ["Group of the -20 C route", "Scanned", *map(capital, TESTED)], [[capital(part), f"{m[:4]}-{m[4:]}", *(v.get(n, "none") for n in TESTED)] for (part, m), v in months.items()]),
            tables.table("Direction of the microRNAs of three published models", ["Source", "MicroRNA", "Cancers of the -80 C route", "Cancers of the -20 C route, against benign patients", "Cancers of the -20 C route, against others"], direction)]


def slide_series(data, later):
    own = data["ranking"]["own cancers"]
    rows = [[capital(n), v["own"], f"{g[0].upper()}{g[1:]}", r["samples"], area(r)] for n, v in own.items() for g, r in v["against"].items()]
    rows += [["Pancreatic and biliary", r["own"], f"Volunteers, series {k}", r["volunteers"], area(r)] for k, r in data["ranking"]["pancreatic and biliary inside one series"].items()]
    rows += [[capital(n), r["own"], f"{g[0].upper()}{g[1:]}", r["samples"], area(r)] for n, v in later.items() for g, r in v.items()]
    models = list(data["calls"])
    fraction = lambda r: f"{r['called_cancer']}/{r['total']}"
    calls = [[capital(g), *(fraction(data["calls"][m][g]) for m in models), f"{data['miR-4257 median'][g]:.1f}"] for g in sorted(data["groups"], key=lambda g: (g.endswith("late"), g))]
    return [tables.table("Ranking in GSE59856 by slide series", ["Index", "Own cancers", "Compared with", "Samples", "AUC"], rows),
            tables.table("Calls in GSE59856 by group and slide series", ["Group and part", *map(capital, models), "miR-4257"], calls)]


def rebuilt_models(model):
    fraction = lambda r: f"{r['called_cancer']:,}/{r['total']:,}"
    pair = lambda two: " / ".join(f"{v:.3f}" for v in two)
    first, second, draws = tables.read("rebuilt-by-route"), tables.read("seven-cancers"), tables.read("draws")
    routes, repeats = second["routes"], second["repeats"]
    weights = lambda w: ", ".join(f"{n.removeprefix('hsa-')} {v:.4f}" for n, v in w.items())
    span = lambda low_high, total: f"{low_high['lowest']:,} to {low_high['highest']:,} of {total:,}"
    parts = {"cancers, GSE211692": "Cancers of GSE211692 without breast cancer", "cancers, GSE59856": "Cancers of GSE59856", "volunteers, GSE59856": "Volunteers of GSE59856", "benign patients": "Benign patients", "outside controls": "Outside controls"}
    rows = [["MicroRNAs and weights", weights(model["weights"]), weights({k: v for k, v in second["model"].items() if k.startswith("hsa-")})],
            ["Lowest and highest weighted sum", *(f"{m['low']:.4f}, {m['high']:.4f}" for m in (model, second["model"]))], ["Cut-off", "6", "5.3"],
            ["Sensitivity / specificity, published", "0.990 / 0.990", pair(second["entry"]["printed"])],
            ["Sensitivity / specificity, ours", "0.992 / 0.990", pair(second["entry"]["own"])],
            ["GSE211692, cancers without breast cancer, -20 C", fraction(first["GSE211692, without GSE137140"]["all but breast cancer"]), fraction(routes["GSE211692, without the draw"]["all but breast cancer"])],
            ["GSE59856, cancers, -80 C", *(fraction(r["GSE59856"]["all cancers"]) for r in (first, routes))],
            ["GSE59856, volunteers, -80 C", *(fraction(r["GSE59856"]["healthy control"]) for r in (first, routes))],
            ["GSE201359, urothelial cancers, -80 C", *(fraction(r["GSE201359"]["UC"]) for r in (first, routes))],
            ["GSE73002, breast cancers, -20 C", *(fraction(r["breast"]["all"]["-20 C"]) for r in (first, routes))],
            ["GSE73002, breast cancers, -80 C", *(fraction(r["breast"]["all"]["-80 C"]) for r in (first, routes))],
            ["GSE211692, benign patients, -20 C", fraction(first["GSE211692"]["benign patients"]), fraction(routes["GSE211692, without the draw"]["benign patients"])],
            ["GSE211692, outside controls, -80 C", fraction(first["GSE211692"]["outside controls"]), fraction(routes["GSE211692, without the draw"]["outside controls"])],
            ["200 draws: entry condition passed", str(draws["passed"]), str(repeats["passed"])]]
    rows += [[f"200 draws: {label[0].lower() if not label.startswith('GSE') else label[0]}{label[1:]}", span(draws["all draws"][k], draws["totals"][k]), span(repeats["called cancer"][k], repeats["totals"][k])] for k, label in parts.items()]
    return tables.table("The two rebuilt models for several cancers", ["Part or count", "Model of [p804]", "Model of [p811]"], rows)


def further_models(data, pairs):
    fraction = lambda r: f"{r['called_cancer']}/{r['total']}"
    types = list(tables.TYPES)
    wide = {"miRBiT": "mirbit", "Lung 2020": "lung", "Four-microRNA model (rebuilt)": "p804"}
    rows = [[name, "nine series", *(fraction(data["cancer hospital, nine series"][key][t]) for t in types)] for name, key in wide.items()]
    rows += [[capital(name), "GSE211692", *(fraction(r[t]) for t in types)] for name, r in data["benign"].items() if name not in ("miRBiT", "lung 2020")]
    measures = ("sensitivity", "specificity", "balanced_accuracy")
    held = [[tables.TYPES[t], label, *(f"{pairs['held_out_types'][t][key][m]['mean']:.2f}" for m in measures)] for t in types for key, label in (("pair_classifier", "Pair classifier"), ("mirbit", "miRBiT"))]
    return [tables.table("Benign patients called cancer by type of disease", ["Model", "Samples from", *(tables.TYPES[t] for t in types)], rows),
            rebuilt_models(data["rebuilt model"]),
            tables.table("Pair classifier in benign types left out of training", ["Type left out", "Model", "Sensitivity", "Specificity", "Balanced accuracy"], held)]


RULES = {"prostate": "Prostate index", "five pairs, glioma": "Five pairs, glioma", "five pairs, glioma, strict reading": "Five pairs, strict reading", "thirteen pairs, ovary": "Thirteen pairs, ovary", "one microRNA, stomach": "One microRNA, stomach"}
SOURCES = {"prostate": "[p850]", "five pairs, glioma": "[p818]", "thirteen pairs, ovary": "[p820]", "one microRNA, stomach": "[p795]"}


COLUMNS = {**RULES, "four pairs, oesophagus": "Four pairs, oesophagus", "thirteen cancers": "Thirteen cancer types", "rebuilt": "Four microRNAs, rebuilt"}


def all_rules(data, later, thirteen, rest, built):
    pairs, own = later["four pairs, oesophagus"], "own cancers, not in the dataset of the rule"
    moved = {n: r | {own: r["own cancers, not in the datasets of the model"]} for n, r in rest.items()}
    whole = built["GSE211692"] | {own: built["GSE211692, without GSE137140"]["all but breast cancer"]}
    return {"first": data["GSE211692"] | {"rebuilt": whole} | {"four pairs, oesophagus": pairs["GSE211692 by group"] | pairs["GSE211692"] | {own: None}, "thirteen cancers": thirteen["GSE211692"] | moved["thirteen cancers"]},
            "cold": data["GSE59856"] | {"rebuilt": built["GSE59856"]} | {"four pairs, oesophagus": pairs["GSE59856"], "thirteen cancers": thirteen["GSE59856"]["by label"]},
            "second": data["GSE201359"] | {"rebuilt": built["GSE201359"]} | {n: r["GSE201359"] for n, r in rest.items()}, "breast": data["GSE73002"]["breast"] | {"rebuilt": built["breast"]} | {n: r["breast"] for n, r in rest.items()},
            "prostate": data["GSE73002"]["prostate disease"] | {"rebuilt": built["prostate disease"]} | {n: r["prostate disease"] for n, r in rest.items()}}


def reproduction(data, later, thirteen):
    pair = lambda two: " / ".join(f"{v:.3f}" for v in two)
    equal = lambda r: f"{100 * r['share']:.1f}%"
    pairs, whole = later["four pairs, oesophagus"], thirteen["entry"]
    rows = [[RULES[n], SOURCES[n], r["series"], pair(r["printed"]), pair(r["own"]), equal(data["equal calls under both releases"][n])] for n, r in data["reproduction"].items()]
    rows += [["Four pairs, oesophagus", "[p812]", g, f"{r['printed']:.3f} / -", f"{r['reversed']['share']:.3f} / -", equal(pairs["equal calls under both releases"])] for g, r in pairs["recall"].items() if r["printed"]]
    return rows + [["Thirteen cancer types", "[p809]", "GSE106817, GSE112264, GSE113486, GSE113740", pair(whole["printed"]), pair(whole["own"]), equal(thirteen["equal calls under both releases"])]]


def further_rules(data, later, thirteen, rest, built):
    blank = lambda r: f" ({r['left_out_blank']} blank)" if r.get("left_out_blank") else ""
    fraction = lambda r: f"{r['called_cancer']:,}/{r['total']:,}{blank(r)}" if r else "none"
    calls = all_rules(data, later, thirteen, rest, built)
    line = lambda label, get: [label, *(fraction(get(n)) for n in COLUMNS)]
    kinds = {"all cancers": "All cancers", "gastric cancer": "Stomach cancer", "prostate cancer": "Prostate cancer", "esophageal squamous cell cancer": "Oesophageal cancer", "own cancers, not in the dataset of the rule": "Cancers of the type of the rule, not in its own dataset", "benign patients": "Benign patients, cancer hospital"}
    rows = [line(f"GSE211692, {label[0].lower()}{label[1:]}, -20 C", lambda n: calls["first"][n][k]) for k, label in kinds.items()]
    rows += [line("GSE211692, outside controls, -80 C", lambda n: calls["first"][n]["outside controls"])]
    rows += [line(f"GSE59856, {k}, -80 C", lambda n: calls["cold"][n][k]) for k in calls["cold"]["prostate"]]
    rows += [line(f"GSE201359, {label}, -80 C", lambda n: calls["second"][n][k]) for k, label in (("UC", "urothelial cancer"), ("HV", "healthy volunteers"), ("DM", "diabetes patients"))]
    rows += [line(f"GSE73002, breast cancer, {period}, {route}", lambda n: calls["breast"][n][period][route]) for period in ("all", "September 2014", "May 2015", "8 May 2015") for route in ("-20 C", "-80 C")]
    september = tables.read("pair-orders")["benign, September 2014, other models"]
    rows += [line("GSE73002, benign breast disease, September 2014, -20 C", lambda n: september.get(n))]
    rows += [line("GSE73002, 51 prostate cancers and 42 benign patients, -80 C", lambda n: calls["prostate"][n])]
    return [tables.table("Further printed rules", ["Rule", "Source", "Dataset", "Published", "Ours", "Equal calls, release 20 and 21"], reproduction(data, later, thirteen)),
            tables.table("Samples called cancer by the further printed rules", ["Group", *COLUMNS.values()], rows)]


def pooled(groups, word):
    chosen = [r for k, r in groups.items() if word in k]
    return short({k: sum(r[k] for r in chosen) for k in ("called_cancer", "total")})


def source_audit(audit):
    rows = []
    for key, name in (("mirbit", "miRBiT"), ("lung", "Lung 2020"), ("p804", "Four-microRNA model (rebuilt)")):
        for label, part, rates in (("all samples", audit[key], audit[key]["rates"]), ("without training samples", audit[key]["without_training_samples"], audit[key]["without_training_samples"]["rates"])):
            gap = part["source_difference"]
            sources = [short(rates["sources"][k]) if k in rates["sources"] else "none" for k in ("cancer hospital", "Yokohama", "geriatrics", "unknown")]
            rows.append([name, label, *sources, f"{100 * gap['difference']:.1f} ({100 * gap['interval'][0]:.1f} to {100 * gap['interval'][1]:.1f})", f"{gap['p']:.4f}"])
    return [tables.table("Source audit with all sources and without training samples", ["Model", "Samples", "Cancer hospital", "Yokohama clinic", "Geriatrics centre", "Source not stated", "Difference in points (95% interval)", "p"], rows)]


def inside(data, hospital):
    warm, cold = data["GSE211692"], data["miRBiT, -80 C"]
    row = lambda model, route, series, other, period, r: [model, route, series, other, period, f"{r['cancers']:,}", f"{r['others']:,}", area(r)]
    rows = []
    for key, name in (("mirbit", "miRBiT"), ("thirteen", "Thirteen cancer types"), ("p804", "Four-microRNA model (rebuilt)")):
        rows.append(row(name, "-20 C", "GSE211692", "Benign patients", "all months", warm[key]["benign"]))
        rows += [row(name, "-20 C", "GSE211692", "Benign patients", f"{m[:4]}-{m[4:]}", r) for m, r in warm[key]["months"].items()]
        rows.append(row(name, "both", "GSE211692", "Outside controls, -80 C", "all months", warm[key]["outside"]))
    rows += [row("miRBiT", "-80 C", series, capital(k), "not known" if series == "GSE59856" else "all months", r) for series in ("GSE59856", "GSE201359") for k, r in cold[series].items()]
    parts = {"all": "", "outside": ", without GSE211692", "inside": ", only GSE211692", "3 September 2014": ""}
    others = {"-80 C": "People without cancer", "-20 C": "Benign breast disease"}
    rows += [row("miRBiT", route, "GSE73002", others[route] + parts[k], k if k.startswith("3") else "all months", r) for route, v in hospital["miRBiT, GSE73002"].items() for k, r in v.items()]
    rows += [row("Thirteen cancer types, without its datasets", "-20 C", "GSE211692", "Benign patients", m if m == "all months" else f"{m[:4]}-{m[4:]}", r) for m, r in hospital["thirteen, outside its datasets"].items()]
    groups = {f"{capital(k)}, GSE211692": v for k, v in warm["votes"].items()} | {capital(k) if "GSE" in k else f"{capital(k)}, GSE59856": v for k, v in cold["votes"].items()} | {f"{capital(k)}, GSE73002": v for k, v in hospital["votes"].items()}
    return [tables.table("Ranking inside one storage route", ["Model", "Route", "Series", "Compared with", "Scan month", "Cancers", "Others", "AUC"], rows),
            tables.table("Votes of miRBiT", ["Group", "0 votes", "1 vote", "2 votes", "3 votes", "4 votes"], [[g, *(f"{v[str(n)]:,}" for n in range(5))] for g, v in groups.items()])]


def training_measures():
    mean = lambda method, arm, held, part: np.mean([guard.read_json(f)[part] for f in sorted(UNITS.glob(f"{method}__{arm}__{held}__s*.json"))])
    parts = ("sensitivity", "specificity", "specificity_outside")
    rows = [[tables.TYPES[h], f"`{a}`", label, *(f"{mean(method, a, h, part):.2f}" for part in parts), *((f"{mean(method, a, h, 'brier'):.3f}", f"{mean(method, a, h, 'calibration_slope'):.2f}") if method == "logistic" else ("not computed", "not computed"))]
            for h in HELD_OUT for a in ARMS for method, label in (("logistic", "attempt 1"), ("cutoff", "attempt 2"))]
    return [tables.table("Measures of the training experiment", ["Unseen benign type", "Training controls", "Attempt", "Sensitivity", "Specificity, unseen type", "Specificity, outside controls", "Brier score", "Calibration slope"], rows)]


def late_ages(data):
    fraction = lambda r: "none" if r is None else f"{r['called_cancer']}/{r['total']}"
    return [tables.table("Cancers found by age and sex, further models", ["Group", *(capital(n) for n in data)], [[capital(g), *(f"{fraction(v['-20 C'][g])}; {fraction(v['-80 C'][g])}" for v in data.values())] for g in next(iter(data.values()))["-20 C"]])]


def urothelial(rules):
    pair = lambda two: " / ".join(f"{v:.2f}" for v in two)
    rows = [[n, pair(r["entry"]["printed_training"]), pair(r["entry"]["printed"]) if r["entry"]["compared_with"] == "validation" else "not printed", pair(r["entry"]["own"]), r["entry"]["status"],
             *(short(r["GSE211692"][k]) for k in ("own type", "benign", "outside")), *(short(r["GSE73002"][k]) if r["GSE73002"] else "not in the public data" for k in ("-20 C", "-80 C")), pooled(r["GSE59856"], "cancer"), pooled(r["GSE59856"], "healthy"), tables.spread(r["GSE211692"]["auc, benign"]["auc"], r["GSE211692"]["auc, benign"]["interval"])] for n, r in rules.items()]
    return [tables.table("Twelve printed rules for urothelial cancer", ["Rule", "Printed, training", "Printed, validation", "Ours, all samples", "Entry condition", "Bladder cancer, -20 C", "Benign patients, -20 C", "Outside controls, -80 C", "Breast cancer GSE73002, -20 C", "Breast cancer GSE73002, -80 C", "Cancers GSE59856, -80 C", "Volunteers GSE59856, -80 C", "AUC, bladder cancer against benign patients"], rows)]


def planted(data):
    verdict = lambda ok: "pass" if ok else "FAIL"
    rows = []
    for name, r in data["indices"].items():
        shift, mark, moved = r["known_shift"]["found"], r["known_sensitivity"]["marked"], r["transplant"]
        rows += [[capital(name), "No difference", "marked in at most 5% of draws; Fisher test below 0.05 in at most 7%", f"{100 * r['no_difference']['marked']:.1f}%; {100 * r['no_difference']['fisher_below_0.05']:.1f}%", verdict(r["no_difference"]["pass"])],
                 [capital(name), "Known shift, 0 to 2 log2 units", "found equals expected at all five shifts", ", ".join(f"{v['audit']} of {v['expected']}" for v in shift.values()), verdict(r["known_shift"]["pass"])],
                 [capital(name), "Known sensitivity of 5, 20, 50, 90%", "marked in at least 95% of draws at 5 and 20%, at most 5% at 50 and 90%", ", ".join(f"{100 * v:.1f}%" for v in mark.values()), verdict(r["known_sensitivity"]["pass"])],
                 [capital(name), "Values moved between datasets", "same count in the other dataset, both directions", f"{'/'.join(map(str, moved['minus20_values_in_minus80_rows']))} and {'/'.join(map(str, moved['minus80_values_in_GSE211692']))}", verdict(moved["pass"])]]
    rows.append(["miRBiT", "Constant added; pairs reversed", "no call changes; no sample called cancer", f"{data['mirbit']['calls_changed_by_a_constant']}; {data['mirbit']['called_after_lowering']}", verdict(data["mirbit"]["pass"])])
    return [tables.table("Test of the audit procedure with planted answers", ["Model", "Planted", "Pass limit", "Result", "Verdict"], rows)]


def all_tables():
    d, p, s = tables.read("rivals"), tables.read("periods"), tables.read("surgery")
    later, thirteen, rest = tables.read("later-rules"), tables.read("thirteen-cancers"), tables.read("completion")
    built = tables.read("rebuilt-by-route")
    swung = p["swings"] | later["months"] | {"thirteen cancer types": rest["thirteen cancers"]["months"], "four microRNAs, rebuilt": built["months"], "seven cancer types, rebuilt": tables.read("seven-cancers")["routes"]["months"]}
    return [*breast(d["breast"], p["one_hospital"]["breast index against benign breast disease"]), *release(d["release"]), *scans(d["scans"]), *across(d["across_types"]["calls"]), *ranking(d["across_types"]["inside -20 C"], d["reverse_ranking"], p["own_types"]),
            *transfer(d["saved_models"]), *marker({**d["marker"], **tables.read("late-marker")["marker"]}), *side_models(), *stage(d["stage"]), *swings(swung, s["reverse_by_month"]), *same_month(p["same_month"]), *one_hospital(p["one_hospital"]["all indices"]),
            *surgery(s, {**tables.read("late-counter")["surgery"], **tables.read("seven-counter")["surgery"]}), *planted(tables.read("planted")), *same_months(tables.read("same-month"), tables.read("late-counter")["same months"]), *slide_series(tables.read("slide-series"), tables.read("late-series")), *further_models(tables.read("benign-types"), tables.read("pair-classifier")), *further_rules(tables.read("further-rules"), later, thirteen, rest, built), *urothelial(later["twelve rules"]), *source_audit(tables.read("audit")), *inside(tables.read("inside-route"), tables.read("inside-hospital")), *training_measures(), *late_ages(tables.read("late-marker")["age and sex"])]
