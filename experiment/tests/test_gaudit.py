import numpy as np
import pytest

import gaudit


def _data(signal, seed=0):
    rng = np.random.default_rng(seed)
    attribute = np.repeat([0, 1], 200)
    x = rng.normal(size=(400, 5))
    x[:, 0] += signal * attribute
    return x, attribute, rng.permutation(np.arange(400) // 4)


def test_detects_a_strong_attribute_and_not_noise():
    assert gaudit.detectability(*_data(8.0))["adjusted_mutual_information"] > 0.9
    assert abs(gaudit.detectability(*_data(0.0))["adjusted_mutual_information"]) < 0.05


def test_slides_never_cross_folds_and_every_sample_is_predicted():
    x, attribute, slides = _data(1.0)
    folds = gaudit.folds(attribute, slides)
    assert sorted(np.concatenate([test for _, test in folds])) == list(range(400))
    assert all(not set(slides[a]) & set(slides[b]) for a, b in folds)


def test_fold_count_drops_to_the_slides_of_the_small_group():
    attribute = np.array([0] * 40 + [1] * 6)
    slides = np.array([f"a{i // 2}" for i in range(40)] + ["b0"] * 2 + ["b1"] * 2 + ["b2"] * 2)
    assert len(gaudit.folds(attribute, slides)) == 3


def test_constant_attribute_is_undefined():
    x, _, slides = _data(0.0)
    assert gaudit.detectability(x, np.zeros(400, int), slides) is None


def test_age_bands_are_five_years_and_missing_stays_out():
    assert gaudit.age_band(np.array([64.0, 65.0, 69.9, np.nan])).tolist() == [12, 13, 13, -1]


def test_interval_is_the_basic_bootstrap():
    low, high = gaudit.basic_interval(0.5, np.linspace(0.4, 0.7, 1001))
    assert (low, high) == pytest.approx((0.3075, 0.5925))
