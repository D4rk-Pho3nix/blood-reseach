import json

from settings import SECONDARY

read = lambda name: json.loads((SECONDARY / f"{name}.json").read_text())


def test_groups_by_age_add_up():
    for routes in read("late-marker")["age and sex"].values():
        for groups in routes.values():
            for part in ("called_cancer", "total"):
                assert groups["men"][part] + groups["women"][part] == groups["all"][part]


def test_marker_range_matches_the_first_run():
    assert read("late-marker")["marker"]["one microRNA, stomach"]["range"] == read("rivals")["marker"]["stomach"]["range"]
