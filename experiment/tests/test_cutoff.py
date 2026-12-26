import numpy as np
import pytest

import cutoff
import training
from test_training import pool


def test_the_hardest_control_group_decides_the_cut():
    cancers = np.array([2.0, 3.0, 4.0, 5.0])
    controls = {"easy": np.full(100, -5.0), "hard": np.array([1.0, 1.0])}
    assert cutoff.learn(cancers, controls) == pytest.approx(1.5)


def test_a_tie_takes_the_middle_of_the_longest_run():
    assert cutoff.learn(np.array([4.0, 6.0]), {"a": np.array([-4.0, -6.0])}) == pytest.approx(0.0)


def test_a_small_hard_group_is_not_outvoted_by_a_large_easy_group():
    cancers = np.array([0.0, 2.0, 2.0, 2.0])
    controls = {"easy": np.full(1000, -9.0), "hard": np.array([1.0])}
    assert 1.0 < cutoff.learn(cancers, controls) < 2.0


def recorded_rounds(share):
    groups, slides, x = pool()
    sites = np.where(groups == "outside", np.where(np.arange(len(groups)) % 2, "Yokohama", "geriatrics"), groups)
    split = training.build_split(groups, slides, "prostate", 1)
    rows = np.concatenate([split.train_cancers, training.arm_controls(split, share)])
    position = np.arange(len(x), dtype=np.float32)[:, None]
    seen = []

    class Recorder:
        def __init__(self, fitted):
            self.fitted = fitted

        def predict_proba(self, z):
            seen.append((self.fitted, z[:, 0].astype(int)))
            return np.full((len(z), 2), 0.5)

    cutoff.out_of_group_scores(position[rows], sites[rows], slides[rows], np.random.default_rng(0), lambda z, y, _: Recorder(z[:, 0].astype(int)))
    return seen, rows, sites, slides


@pytest.mark.parametrize("share, groups", [(0.5, 4), (0.0, 2), (1.0, 2)])
def test_each_round_hides_one_control_group_and_all_its_slides(share, groups):
    seen, rows, sites, slides = recorded_rounds(share)
    assert len(seen) == groups
    for fitted, scored in seen:
        left_out = set(sites[scored]) - {"cancer"}
        assert len(left_out) == 1
        assert not left_out & set(sites[fitted])
        assert not set(slides[fitted]) & set(slides[scored])
        assert set(fitted) <= set(rows) and "prostate" not in set(sites[fitted])
    assert sorted(np.concatenate([s for _, s in seen])) == sorted(rows)


def test_calls_follow_the_cut_on_saved_scores():
    arrays = {"test_cancers_scores": np.array([0.9, 0.4]), "test_controls_scores": np.array([0.7, 0.1, 0.2]), "test_outside_scores": np.array([0.1])}
    result = cutoff.evaluate(arrays, cut=float(np.log(0.8 / 0.2)))
    assert (result["sensitivity"], result["specificity"], result["missed_cancers"], result["false_alarms"]) == (0.5, 1.0, 1, 0)
