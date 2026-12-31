import json

from settings import SECONDARY

read = lambda name: json.loads((SECONDARY / f"{name}.json").read_text())


def test_votes_agree_with_the_calls_printed_before():
    votes, groups = read("inside-hospital")["votes"], read("storage-shimomura")["groups"]
    for label, group in (("breast cancers, -80 C", "breast_cancer_minus80"), ("breast cancers, -20 C", "breast_cancer_minus20"), ("people without cancer, -20 C", "benign_breast_minus20")):
        called = groups[group]["mirbit"]["called_cancer"]
        assert votes[label]["3"] + votes[label]["4"] <= called <= votes[label]["2"] + votes[label]["3"] + votes[label]["4"]
