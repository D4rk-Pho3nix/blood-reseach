import json

from settings import SECONDARY

read = lambda name: json.loads((SECONDARY / f"{name}.json").read_text())


def test_the_planned_values_are_repeated():
    split = read("late-series")
    assert split["thirteen cancer types"]["all cancers, volunteers"]["auc"]["auc"] == read("thirteen-cancers")["GSE59856"]["auc"]["healthy control"]["auc"]
    assert split["four pairs, oesophagus"]["volunteers"]["auc"]["auc"] == read("later-rules")["four pairs, oesophagus"]["GSE59856, auc"]["healthy control"]["auc"]
