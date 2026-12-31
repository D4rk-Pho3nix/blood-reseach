import json

import pytest

from settings import SECONDARY


def test_ranking_with_all_pairs_matches_the_earlier_run():
    ranking = json.loads((SECONDARY / "pair-orders.json").read_text())["AUC of the votes without one pair, unseen"]
    assert round(ranking["none"]["auc"], 2) == 0.72


def test_shares_match_the_first_run():
    new, old = (json.loads((SECONDARY / f"{n}.json").read_text()) for n in ("pair-orders", "storage-shimomura"))
    for group, rules in new["all"].items():
        assert {k: r["share"] for k, r in rules.items()} == pytest.approx(old["groups"][group]["rules"])
