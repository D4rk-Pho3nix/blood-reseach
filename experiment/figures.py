import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

PAPER = Path(__file__).resolve().parent.parent / "study/paper"
OUT = PAPER / "figures"
WARM, COLD = "#d9570f", "#257de0"
INK, SOFT, GRID = "#191919", "#666666", "#e4e4e4"
WIDTH = 7.1
STYLE = {"-20 C": (WARM, "s"), "-80 C": (COLD, "o")}
NAMES = {"-20 C": "−20 °C route", "-80 C": "−80 °C route"}
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 7.5, "axes.edgecolor": SOFT, "axes.linewidth": 0.6, "text.color": INK, "axes.labelcolor": INK,
                     "xtick.color": SOFT, "ytick.color": INK, "svg.fonttype": "none", "pdf.fonttype": 42, "svg.hashsalt": "serum"})


def read(name):
    return json.loads((PAPER / f"results-secondary/{name}.json").read_text())


def save(figure, name):
    OUT.mkdir(exist_ok=True)
    for kind, extra in (("pdf", {"metadata": {"CreationDate": None}}), ("svg", {"metadata": {"Date": None}}), ("png", {"dpi": 720})):
        figure.savefig(OUT / f"{name}.{kind}", bbox_inches="tight", facecolor="white", **extra)
    plt.close(figure)


def point(axis, y, rate, route, seen):
    colour, marker = STYLE[route]
    low, high = (100 * q for q in rate["interval"])
    axis.plot([low, high], [y, y], color=colour, lw=1.4, solid_capstyle="round", zorder=2, clip_on=False)
    axis.plot(100 * rate["called_cancer"] / rate["total"], y, marker, ms=6, mfc="white" if seen else colour, mec=colour, mew=1.3, zorder=3, clip_on=False)
    axis.annotate(f"{rate['called_cancer']:,}/{rate['total']:,}", (1.03, y), xycoords=("axes fraction", "data"), va="center", color=INK, fontsize=7)


def percent_axis(axis, label):
    axis.set(xlim=(-2, 102), xlabel=label, xticks=range(0, 101, 25))
    axis.grid(axis="x", color=GRID, lw=0.6)
    axis.set_axisbelow(True)
    axis.spines[["top", "right", "left"]].set_visible(False)
    axis.tick_params(axis="y", length=0)


def legend(figure, **where):
    marks = [Line2D([], [], color=c, marker=m, ms=6, lw=1.4, label=NAMES[r]) for r, (c, m) in STYLE.items()]
    marks += [Line2D([], [], color=SOFT, marker="D", ms=5, lw=0, label="not used to build the model"),
              Line2D([], [], color=SOFT, marker="D", ms=5, lw=0, mfc="white", label="includes samples used to build the model")]
    figure.legend(handles=marks, frameon=False, fontsize=7, **where)


def study():
    counts = read("accounting")
    s, d = counts["samples"], counts["datasets"]
    figure, axis = plt.subplots(figsize=(WIDTH, 5.95))
    axis.set(xlim=(0, 100), ylim=(-19.2, 72))
    axis.axis("off")

    def box(x, y, w, h, title, lines, edge=SOFT, fill="white"):
        axis.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.9", fc=fill, ec=edge, lw=1.1))
        axis.text(x + w / 2, y + h - 1.6, title, ha="center", va="top", fontsize=7.6, fontweight="bold")
        axis.text(x + w / 2, y + h - 4.7, "\n".join(lines), ha="center", va="top", fontsize=6.4, linespacing=1.45)

    def arrow(start, end):
        axis.add_patch(FancyArrowPatch(start, end, arrowstyle="-|>", mutation_scale=8, color=SOFT, lw=0.9, shrinkA=1, shrinkB=1))

    warm, cold = "#fdf1ea", "#ecf4fd"
    axis.text(50, 69.2, "Storage as stated in the source papers, by group", ha="center", va="bottom", fontsize=6.8, color=SOFT)
    box(1, 54, 47, 14, "−20 °C route", ["biobank serum, Tokyo hospital campus", "cancers and benign patients of the cancer hospital", "one week at 4 °C before freezing (three papers)"], WARM, warm)
    box(52, 54, 47, 14, "−80 °C route", ["geriatrics centre and Yokohama clinic: cancer-free only", "GSE73002: 74 breast cancers and 51 prostate cancers*", "GSE59856 and GSE201359: cancers and controls"], COLD, cold)
    box(1, 37, 98, 11, "Linking of physical samples by chip code",
        [f"{len(d)} GEO series in the analyses   |   sample map of {s['map_rows']:,} entries   |   {s['audited']:,} distinct cancer-free samples audited",
         "removes repeated samples, finds samples used to build a model"])
    box(1, 20, 73, 11, "Published models, formula and cut-off unchanged",
        ["entry condition: reproduce the published accuracy", "18 cancer-specific and 4 multi-cancer models* passed; 10 failed"])
    box(76, 20, 23, 11, "Training experiment", ["secondary, GSE211692", "three control mixes"])
    tests = [("Cancer-free samples", ["calls by source hospital", "GSE211692 and", "8 further series"]),
             ("Other storage route", ["−80 °C: 13 models*", "400, 128 and 51* cancers", "−20 °C: 5 models*"]),
             ("One hospital", ["both routes, GSE73002", "1,206 and 74 cancers", "exploratory"]),
             ("Locked success rule", ["attempt 1: failed", "attempt 2: exploratory", "GSE201359, GSE59856*"])]
    for x, (title, lines) in zip((1, 26, 51, 76), tests):
        box(x, 0.5, 23, 13.5, title, lines)
        arrow((x + 11.5, 20), (x + 11.5, 14))
        if x < 76:
            arrow((x + 11.5, 0.5), (x + 11.5, -4.5))
    box(1, -18.7, 73, 14.2, "Checks of the pattern",
        ["value distribution   |   chip slides   |   blank values   |   overlap with training samples", "array release*   |   scan period*   |   haemolysis marker*   |   age, sex and stage*", "counter-evidence: breast index; liver disease patients stored at −80 °C (GSE113740)"])
    arrow((24.5, 54), (24.5, 48))
    arrow((75.5, 54), (75.5, 48))
    arrow((37.5, 37), (37.5, 31))
    arrow((87.5, 37), (87.5, 31))
    save(figure, "figure1_study")


def routes():
    models, robust, kojima, shimomura, final, extra = (read(n) for n in ("multi-model", "robustness", "storage-kojima", "storage-shimomura", "final-test", "figure-data"))
    back = read("crossroute")["reverse"]
    breast, groups = robust["breast 2016"]["GSE73002"], shimomura["groups"]
    places = final["models"]["mirbit"]
    further = read("further-rules")
    pairs = further["GSE73002"]["breast"]["five pairs, glioma"]["all"]
    four, thirteen, unseen = read("later-rules")["four pairs, oesophagus"], read("thirteen-cancers"), read("completion")["thirteen cancers"]
    rebuilt, seven = read("rebuilt-by-route"), read("seven-cancers")["routes"]
    far, late, near = "GSE59856", "GSE201359", "GSE73002"
    locked = [(f"{n.capitalize()} index", models[n]["gse211692"]["own_cancer_minus20"], True, models[n]["minus80"]["cancers"], False, late if n == "bladder" else far) for n in ("oesophagus", "liver", "stomach", "bladder")]
    locked += [("miRBiT: bladder cancer", extra["mirbit_bladder_GSE211692"], True, None, False, ""),
               ("miRBiT: urothelial cancer, Yokohama", None, False, places["yokohama_cancers"], False, late),
               ("miRBiT: urothelial cancer, Kanagawa", None, False, places["kanagawa_cancers"], False, late),
               ("miRBiT: six cancer types", None, False, kojima["all_cancers"]["mirbit"], False, far)]
    added = [("Prostate index*", further["GSE211692"]["prostate"]["prostate cancer"], True, further["GSE73002"]["0 of 51"], False, near),
             ("Oesophagus, four pairs*", four["GSE211692"]["own type"], True, four["GSE59856"]["esophagus cancer"], False, far),
             ("Stomach, one microRNA*", further["GSE211692"]["one microRNA, stomach"]["gastric cancer"], True, further["GSE59856"]["one microRNA, stomach"]["stomach cancer"], False, far),
             ("Thirteen-cancer model: all types*", unseen["own cancers, not in the datasets of the model"], False, thirteen["GSE59856"]["all cancers"], False, far),
             ("Four-microRNA model: all but breast*", rebuilt["GSE211692, without GSE137140"]["all but breast cancer"], False, rebuilt["GSE59856"]["all cancers"], False, far),
             ("Seven-cancer model: all but breast*", seven["GSE211692, without the draw"]["all but breast cancer"], False, seven["GSE59856"]["all cancers"], False, far)]
    hospital_rows = [("miRBiT*", groups["breast_cancer_minus20"]["mirbit"], True, groups["breast_cancer_minus80"]["mirbit"], False, near),
                     ("Thirteen-cancer model*", thirteen["GSE73002"]["all"]["-20 C"], True, thirteen["GSE73002"]["all"]["-80 C"], False, near),
                     ("Five pairs of the glioma rule*", pairs["-20 C"], False, pairs["-80 C"], False, near),
                     ("Breast 2016 index*", breast["breast cancer, -20 C (test)"], False, breast["breast cancer, -80 C (training)"], True, near)]
    reverse = [(f"Pancreatic and biliary index: {short}*", back["minus20"][kind], False, back["minus80"][kind], True, far) for short, kind in (("pancreatic", "pancreatic cancer"), ("biliary", "biliary tract cancer"))]
    blocks = {"Locked or planned": locked, "Exploratory: models built on \u221220 \u00b0C cancers": added, "Exploratory: breast cancer, one hospital": hospital_rows, "Exploratory: index built on \u221280 \u00b0C cancers": reverse}
    lines = [line for title, rows in blocks.items() for line in (title, *rows)]
    figure, axis = plt.subplots(figsize=(WIDTH * 0.6, 9.4))
    for i, line in enumerate(lines):
        if isinstance(line, str):
            axis.annotate(line, (-0.62, i + 0.12), xycoords=("axes fraction", "data"), va="center", color=INK, fontsize=7.6, fontweight="bold")
            continue
        _, warm, warm_seen, cold, cold_seen, source = line
        if warm:
            point(axis, i - (0.17 if cold else 0), warm, "-20 C", warm_seen)
        if cold:
            point(axis, i + (0.17 if warm else 0), cold, "-80 C", cold_seen)
        axis.annotate(source, (1.25, i + (0.17 if warm else 0)), xycoords=("axes fraction", "data"), va="center", color=SOFT, fontsize=6.6)
    named = [(i, line[0]) for i, line in enumerate(lines) if not isinstance(line, str)]
    axis.set(yticks=[i for i, _ in named], yticklabels=[n for _, n in named], ylim=(len(lines) - 0.5, -0.7))
    percent_axis(axis, "Cancers found, % (exact 95% interval)")
    axis.annotate("found/tested", (1.03, -0.45), xycoords=("axes fraction", "data"), va="center", color=SOFT, fontsize=6.6)
    axis.annotate("\u221280 \u00b0C data", (1.25, -0.45), xycoords=("axes fraction", "data"), va="center", color=SOFT, fontsize=6.6)
    legend(figure, loc="lower center", bbox_to_anchor=(0.4, 0.0), ncol=2)
    save(figure, "figure2_routes")


def hospital():
    data, groups, breast = {**read("figure-data")["one_hospital"], "September 2014": read("periods")["one_hospital"]["September 2014"]}, read("storage-shimomura")["groups"], read("robustness")["breast 2016"]["GSE73002"]
    benign = {"miRBiT": groups["benign_breast_minus20"]["mirbit"], "Breast 2016": breast["benign breast disease, -20 C"]}
    late_benign = read("pair-orders")["benign, September 2014"]
    figure, axes = plt.subplots(1, 2, figsize=(WIDTH - 1.4, 3.7), sharey=True, gridspec_kw={"wspace": 0.44})
    labels = ["Breast cancer, all", "Breast cancer, May 2015", "Breast cancer, 8 May 2015\n(only shared scan day)", "Breast cancer, 2 and 3 Sept. 2014\n(none in the training of miRBiT)", "Benign breast disease, all", "Benign breast disease,\n3 Sept. 2014"]
    for axis, model, title in zip(axes, ("miRBiT", "Breast 2016"), ("a  miRBiT", "b  Breast 2016 index")):
        for i, period in enumerate(("all", "May 2015", "8 May 2015", "September 2014")):
            point(axis, i - 0.17, data[period]["-20 C"][model], "-20 C", model == "miRBiT" and data[period]["-20 C"]["also_in_GSE211692"] > 0)
            point(axis, i + 0.17, data[period]["-80 C"][model], "-80 C", model == "Breast 2016" or data[period]["-80 C"]["also_in_GSE211692"] > 0)
        point(axis, 5, late_benign[model], "-20 C", False)
        point(axis, 4, benign[model], "-20 C", model == "miRBiT" and data["benign_also_in_GSE211692"] > 0)
        axis.axhline(3.55, color=SOFT, lw=0.6, ls=(0, (3, 3)))
        axis.set(yticks=range(6), yticklabels=labels, ylim=(5.5, -0.6))
        axis.set_title(title, loc="left", fontsize=8.2, fontweight="bold")
        percent_axis(axis, "Called cancer, % (exact 95% interval)")
    legend(figure, loc="lower center", bbox_to_anchor=(0.45, -0.2), ncol=2)
    save(figure, "figure4_one_hospital")


def ranking():
    curves, models = read("figure-data")["roc"], read("multi-model")
    figure, axes = plt.subplots(1, 4, figsize=(WIDTH, 2.35), sharey=True, gridspec_kw={"wspace": 0.12})
    for axis, name, letter in zip(axes, ("oesophagus", "liver", "stomach", "bladder"), "abcd"):
        c, area = curves[name], models[name]["minus80"]["auc"]
        axis.plot([0, 1], [0, 1], color=SOFT, lw=0.7, ls=(0, (3, 3)))
        axis.plot(c["false_positive_rate"], c["sensitivity"], color=COLD, lw=1.6, drawstyle="steps-post", clip_on=False)
        axis.plot(*c["at_published_cut"], "D", ms=6.5, mfc=INK, mec="white", mew=1.0, zorder=4, clip_on=False)
        axis.set(xlim=(0, 1), ylim=(0, 1), xticks=(0, 0.5, 1), yticks=(0, 0.5, 1), aspect="equal")
        axis.set_xticklabels(("0", "0.5", "1"))
        axis.set_yticklabels(("0", "0.5", "1"))
        axis.set_title(f"{letter}  {name.capitalize()}", loc="left", fontsize=8, fontweight="bold")
        high = name in ("oesophagus", "liver")
        axis.text(0.96 if high else 0.05, 0.10 if high else 0.95, f"AUC {area['auc']:.2f}\n({area['interval'][0]:.2f} to {area['interval'][1]:.2f})", ha="right" if high else "left", va="bottom" if high else "top", fontsize=6.8)
        axis.spines[["top", "right"]].set_visible(False)
        axis.set_xlabel(f"{c['cancers']} cancers, {c['cancer_free']} cancer-free", fontsize=6.6, color=SOFT)
    axes[0].set_ylabel("Sensitivity")
    figure.supxlabel("False-positive rate", fontsize=7.5, y=0.0)
    figure.legend(handles=[Line2D([], [], color=COLD, lw=1.8, label="ROC curve, −80 °C route"), Line2D([], [], color=INK, marker="D", mec="white", ms=6.5, lw=0, label="published cut-off")],
                  frameon=False, fontsize=7, loc="lower center", bbox_to_anchor=(0.5, -0.15), ncol=2)
    save(figure, "figure3_ranking")


if __name__ == "__main__":
    study()
    routes()
    hospital()
    ranking()
    print(sorted(p.name for p in OUT.iterdir()))
