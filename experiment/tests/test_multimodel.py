import numpy as np
import pytest

import multimodel


def test_formulas_match_the_locked_plan():
    plan = multimodel.locked_formulas()
    for name, model in multimodel.MODELS.items():
        assert plan[name] == (model.weights, model.constant)


@pytest.mark.parametrize("found, false_calls, expected", [
    ((48, 50), (3, 150), ["holds"]),
    ((2, 50), (0, 150), ["misses cancers at -80 C"]),
    ((50, 50), (149, 150), ["calls everyone cancer"]),
    ((25, 50), (3, 150), ["inconclusive"]),
])
def test_marks(found, false_calls, expected):
    assert multimodel.marks(found, false_calls) == expected


def test_auc_counts_ties_half_and_interval_holds_it():
    result = multimodel.auc(np.array([2.0, 3.0, 4.0]), np.array([1.0, 2.0]))
    assert result["auc"] == pytest.approx(5.5 / 6)
    assert result["interval"][0] <= result["auc"] <= result["interval"][1]
