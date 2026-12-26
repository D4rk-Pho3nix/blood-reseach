import numpy as np

import preprocessing
import secondary
import training
from test_training import pool


def test_ranks_ignore_overall_brightness():
    x = np.array([[1.0, 5.0, 3.0], [10.0, 50.0, 30.0]])
    np.testing.assert_allclose(preprocessing.within_sample_ranks(x), [[0, 1, 0.5], [0, 1, 0.5]])


def test_ranks_give_ties_the_same_value():
    np.testing.assert_allclose(preprocessing.within_sample_ranks(np.array([[2.0, 2.0, 7.0]])), [[0.25, 0.25, 1]])


def test_quantile_maps_a_sample_to_the_training_distribution():
    train = np.array([[1.0, 2.0, 3.0], [3.0, 4.0, 5.0]])
    to_training = preprocessing.quantile_map(train)
    np.testing.assert_allclose(to_training(np.array([[900.0, 100.0, 500.0]])), [[4, 2, 3]])


def test_variants_learn_from_training_rows_only():
    rng = np.random.default_rng(0)
    x, y = rng.normal(8, 1, size=(80, 300)), np.arange(80) < 40
    for name in ("rank", "quantile", "filter_rank"):
        model = secondary.FITS[name](0)(x, y, ~y)
        alone = model.predict_proba(x[:1])
        together = model.predict_proba(np.concatenate([x[:1], np.full((5, 300), 1000.0) + rng.normal(size=(5, 300))]))
        np.testing.assert_allclose(alone[0], together[0], rtol=1e-5)


def test_variants_use_the_samples_of_the_primary_algorithm():
    groups, slides, x = pool()
    first = training.run_split(x, groups, slides, 0.5, "prostate", 2, training.fit_primary)[1]
    other = secondary.run("rank", x, groups, slides, 0.5, "prostate", 2)[1]
    for key in ("train_cancers", "train_controls", "test_cancers", "test_controls", "test_outside"):
        np.testing.assert_array_equal(first[key], other[key])
