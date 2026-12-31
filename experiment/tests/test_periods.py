import numpy as np

import periods


def test_extremes_name_the_lowest_and_highest_month():
    months = np.array(["201501"] * 20 + ["201502"] * 20 + ["201503"] * 19)
    scores = np.array([1.0] * 19 + [-1.0] + [-1.0] * 20 + [1.0] * 19)
    r = periods.extremes(periods.monthly(scores, np.full(59, True), months))
    assert (r["months"], r["lowest"][0], r["highest"][0]) == (2, "201502", "201501") and abs(r["difference"] - 0.95) < 1e-12


def test_a_blank_score_is_not_counted():
    r = periods.monthly(np.array([np.nan] + [1.0] * 20), np.full(21, True), np.array(["201501"] * 21))
    assert r["201501"]["total"] == 20
