import re

import numpy as np

import audit
import crossroute
import further_rules
import guard
import later_rules
import multimodel
import published
import rebuilt
import rivals
import storage
import thirteen_cancers
from settings import SECONDARY


def held(x, chosen):
    at = {n: x[chosen, i] for i, n in enumerate(published.MIRBIT_NAMES)}
    return {f"{a} > {b}": audit._rate((at[a] > at[b]).tolist()) for a, b in published.MIRBIT_RULES}


def votes_without_one_pair(x, cancer, benign):
    at = {n: x[:, i] for i, n in enumerate(published.MIRBIT_NAMES)}
    votes = np.array([at[a] > at[b] for a, b in published.MIRBIT_RULES]).astype(int)
    left_out = {"none": votes.sum(0), **{f"{a} > {b}": votes.sum(0) - v for (a, b), v in zip(published.MIRBIT_RULES, votes)}}
    return {pair: rivals.compare(v[cancer].astype(float), v[benign].astype(float))["auc"] for pair, v in left_out.items()}


def main():
    data, names = rivals.load("GSE73002"), multimodel.titles("GSE73002")
    x = published.columns(data["values"], data["probes"], published.MIRBIT_NAMES)
    group = np.array([storage.GROUPS.get(names[g][:4], storage.GROUPS.get(names[g][:5], "")) for g in data["gsm"]])
    complete, unseen = ~np.isnan(x).any(1), ~np.isin(data["chip"], list(further_rules.members("GSE211692")))
    files = dict(zip(*(next(v for k, v in guard.read_json(crossroute.metadata_file("GSE73002")) if k == name) for name in ("!Sample_geo_accession", "!Sample_supplementary_file"))))
    day = np.array([m[1] if (m := re.search(r"_(20\d{6})_", files[g])) else "" for g in data["gsm"]])
    benign, slide = group == storage.GROUPS["TS_G"], np.array([c.split("_")[0] for c in data["chip"]])
    early, breast = benign & np.char.startswith(day, "201409"), multimodel.index(multimodel.MODELS["breast 2016"], data["values"], data["probes"])
    pairs = {part: {g: held(x, complete & keep & (group == g)) for g in storage.GROUPS.values()} for part, keep in (("all", complete), ("unseen in training", unseen))}
    september = {"miRBiT": storage.rate(published.mirbit, x, early), "Breast 2016": multimodel.rate(breast[early]), "days": sorted(set(day[early])), "slides": sorted(set(slide[early])), "also_in_GSE211692": int((early & ~unseen).sum())}
    others = {name: multimodel.rate(s[early]) for name, s in {"thirteen cancers": thirteen_cancers.scores_of(data), "rebuilt": rebuilt.scores_of(data), "four pairs, oesophagus": later_rules.four_pairs(data), **further_rules.scores_of(data)}.items()}
    cancer = group == storage.GROUPS["TS_B"]
    days = {name: {"cancers": held(x, complete & unseen & cancer & chosen), "benign": held(x, complete & unseen & benign & chosen), "auc": votes_without_one_pair(x, complete & unseen & cancer & chosen, complete & unseen & benign & chosen)["none"]}
            for name, chosen in (("3 September 2014", day == "20140903"), ("other days", day != "20140903"))}
    ranking = votes_without_one_pair(x, complete & unseen & (group == storage.GROUPS["TS_B"]), complete & unseen & benign)
    guard.write_json(SECONDARY / "pair-orders.json", {**pairs, "benign, September 2014": september, "benign, September 2014, other models": others, "AUC of the votes without one pair, unseen": ranking, "unseen by scan day": days})


if __name__ == "__main__":
    main()
