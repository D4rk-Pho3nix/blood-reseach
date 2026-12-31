import numpy as np

import rivals


def test_periods_below_the_smallest_size_and_without_a_date_are_left_out():
    periods = np.array(["201501"] * 5 + ["201502"] * 4 + [""] * 6)
    r = rivals.by_period(np.array([True] * 3 + [False] * 12), periods, np.full(15, True), 5)
    assert list(r) == ["201501"] and (r["201501"]["called_cancer"], r["201501"]["total"]) == (3, 5)


def test_lung_index_equals_the_published_function():
    assert rivals.LUNG.constant == rivals.published.LUNG_CONSTANT
    assert {f"hsa-{n}": w for n, w in rivals.LUNG.weights.items()} == rivals.published.LUNG_WEIGHTS
