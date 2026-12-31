import re

import numpy as np

import further_rules
import guard
import inside_route
import later_rules
import loader
import multimodel
import rivals
import slide_series
import thirteen_cancers
from settings import PAPER, SECONDARY

DAY = "20140903"
SMALLEST = 9


def one_hospital():
    data, names = rivals.load("GSE73002"), multimodel.titles("GSE73002")
    title = np.array([names[g][:4] for g in data["gsm"]])
    files = slide_series.file_names("GSE73002")
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", files[g])) else "" for g in data["gsm"]])
    known = np.isin(data["chip"], list(further_rules.members("GSE211692")))
    s, free = inside_route.votes(data), data["label"] == "non-cancer"
    routes = {"-80 C": (title == "TR_B", free), "-20 C": (title == "TS_B", title == "TS_G")}
    parts = {"all": known | ~known, "outside": ~known, "inside": known}
    result = {r: {p: inside_route.compared(s, ill & m, well & m) for p, m in parts.items() if min((ill & m).sum(), (well & m).sum())} for r, (ill, well) in routes.items()}
    ill, well = routes["-20 C"]
    result["-20 C"]["3 September 2014"] = inside_route.compared(s, ill & (day == DAY), well & (day == DAY))
    groups = {f"{g}, {r}": m for r, pair in routes.items() for g, m in zip(("breast cancers", "people without cancer"), pair)}
    return result, inside_route.counts(s, groups), further_rules.scores_of(data)["prostate"][free]


def thirteen():
    warm = rivals.warm_data()
    built = np.isin(warm["chip"], [c for series in thirteen_cancers.SERIES for c in further_rules.members(series)])
    s, ill, well = thirteen_cancers.scores_of(warm), later_rules.cancer(warm) & ~built, rivals.benign_of(warm) & ~built
    months = {m: (ill & (warm["month"] == m), well & (warm["month"] == m)) for m in np.unique(warm["month"]) if m}
    return {"all months": inside_route.compared(s, ill, well)} | {m: inside_route.compared(s, a, b) for m, (a, b) in months.items() if min(a.sum(), b.sum()) >= SMALLEST}


if __name__ == "__main__":
    loader.require_lock("inside_hospital", PAPER)
    ranking, votes, prostate = one_hospital()
    guard.write_json(SECONDARY / "inside-hospital.json", {"miRBiT, GSE73002": ranking, "votes": votes, "thirteen, outside its datasets": thirteen(), "prostate index, non-cancer": multimodel.rate(prostate)})
