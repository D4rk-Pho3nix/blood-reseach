import numpy as np

import same_month


def test_only_months_with_enough_samples_on_both_sides_are_compared():
    months = np.array(["201501"] * 40 + ["201502"] * 30)
    first = np.array([True] * 20 + [False] * 20 + [True] * 10 + [False] * 20)
    scores = np.where(first, 1.0, -1.0)
    r = same_month.by_month(scores, first, ~first, months)
    assert list(r) == ["201501"] and r["201501"]["-20 C"]["called_cancer"] == 20 and r["201501"]["auc_of_route"]["auc"] == 1.0
