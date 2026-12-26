import numpy as np
import pytest

import metrics


def test_eight_of_ten_cancers_and_three_of_five_controls():
    cancers = np.array([0.9] * 8 + [0.1] * 2)
    controls = np.array([0.2] * 3 + [0.7] * 2)
    outside = np.array([0.1, 0.1, 0.1, 0.9])
    m = metrics.evaluate(cancers, controls, outside)
    assert m["sensitivity"] == 0.8
    assert m["specificity"] == 0.6
    assert m["balanced_accuracy"] == pytest.approx(0.7)
    assert m["specificity_outside"] == 0.75


def test_auc_and_brier_score_by_hand():
    m = metrics.evaluate(np.array([0.8, 0.4]), np.array([0.6, 0.2]), np.array([0.1]))
    assert m["auc"] == 0.75
    assert m["brier"] == pytest.approx((0.04 + 0.36 + 0.36 + 0.04) / 4)


def test_calibration_slope_is_one_for_calibrated_and_a_half_for_overconfident_scores():
    p = np.repeat([0.2, 0.8], 100)
    y = np.concatenate([np.arange(100) < 20, np.arange(100) < 80])
    logit = np.log(p / (1 - p))
    double = 1 / (1 + np.exp(-2 * logit))
    assert metrics.evaluate(p[y], p[~y], p[:1])["calibration_slope"] == pytest.approx(1, abs=0.01)
    assert metrics.evaluate(double[y], double[~y], p[:1])["calibration_slope"] == pytest.approx(0.5, abs=0.01)


def test_undefined_slope_is_null_with_a_reason():
    m = metrics.evaluate(np.array([0.9, 0.8]), np.array([0.1, 0.2]), np.array([0.1]))
    assert m["calibration_slope"] is None
    assert "separated" in m["calibration_slope_reason"]


def test_bootstrap_uses_all_predictions_of_a_drawn_sample_from_both_arms():
    a = [{"cancers": {"c1": True, "c2": True}, "controls": {"k1": True}}, {"cancers": {"c1": True}, "controls": {"k1": True}}]
    b = [{"cancers": {"c1": False, "c2": True}, "controls": {"k1": False}}, {"cancers": {"c1": False}, "controls": {"k1": False}}]
    result = metrics.paired_bootstrap(a, b, replicates=500, seed=0)
    assert result["difference"] == pytest.approx((2 / 3 + 1) / 2)
    assert (result["distinct_cancers"], result["distinct_controls"]) == (2, 1)
    assert result["interval"] == [0.5, 1.0]
