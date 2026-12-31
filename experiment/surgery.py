import numpy as np

import guard
import linking
import loader
import multimodel
import periods
import rivals
from settings import PAPER, SECONDARY

BEFORE, AFTER = "Lung cancer, pre-operation", "Lung cancer, post-operation"
GROUPS = {"cancers": "UC", "healthy volunteers": "HV", "diabetes patients": "DM"}


def slides(chips):
    return {c.split("_")[0] for c in chips}


def around_surgery(warm):
    data = rivals.load("GSE137140")
    before, after = data["label"] == BEFORE, data["label"] == AFTER
    known = set(warm["chip"].tolist())
    calls = {n: {part: {**multimodel.rate(s[m]), "median": float(np.nanmedian(s[m]))} for part, m in (("before", before), ("after", after))} for n, s in periods.scores_of(data).items()}
    return {"calls": calls, "shared_slides": len(slides(data["chip"][before]) & slides(data["chip"][after])), "after_in_GSE211692": sum(c in known for c in data["chip"][after]), "slides_after": len(slides(data["chip"][after]))}


def second_dataset(data, scores):
    return {n: {g: multimodel.rate(s[data["label"] == label]) for g, label in GROUPS.items()} for n, s in scores.items()}


def bladder_months(data, scores, warm, warm_scores):
    s, cancer = scores["bladder"], data["label"] == GROUPS["cancers"]
    tested = {m: multimodel.rate(s[cancer & (data["month"] == m)]) for m in np.unique(data["month"][cancer]) if m}
    late = np.isin([m[:4] for m in warm["month"]], ["2017", "2018"])
    others = {}
    for kind in np.unique(warm["label"]):
        for m in np.unique(warm["month"][late]):
            chosen = (warm["label"] == kind) & (warm["month"] == m)
            if linking.status(kind) == "cancer" and chosen.sum() >= periods.SMALLEST:
                others[f"{kind}, {m}"] = multimodel.rate(warm_scores["bladder"][chosen])
    return {"GSE201359": tested, "GSE211692, 2017 and 2018": others}


def reverse_months(warm, warm_scores):
    s = warm_scores["pancreatic and biliary"]
    return {k: periods.monthly(s, warm["label"] == k, warm["month"]) for k in ("pancreatic cancer", "biliary tract cancer")}


def main():
    loader.require_lock("surgery", PAPER)
    warm, second = rivals.warm_data(), rivals.load("GSE201359")
    warm_scores, scores = periods.scores_of(warm), periods.scores_of(second)
    guard.write_json(SECONDARY / "surgery.json", {"surgery": around_surgery(warm), "GSE201359": second_dataset(second, scores), "bladder_by_month": bladder_months(second, scores, warm, warm_scores),
                                                  "reverse_by_month": reverse_months(warm, warm_scores)})


if __name__ == "__main__":
    main()
