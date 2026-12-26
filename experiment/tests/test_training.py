import numpy as np
import pytest

import training
from settings import ARMS


def pool(seed=0):
    rng = np.random.default_rng(seed)
    sizes = {"cancer": 6000, "outside": 3500, "prostate": 230, "bone_soft_tissue": 279, "breast_ovary": 59}
    groups = np.repeat(list(sizes), list(sizes.values()))
    slides = np.concatenate([[f"{g}{i // 4}" for i in range(n)] for g, n in sizes.items()])
    slides[:40] = [f"breast_ovary{i % 10}" for i in range(40)]
    return groups, slides, rng.normal(size=(len(groups), 5)).astype(np.float32)


@pytest.fixture(scope="module", params=["prostate", "bone_soft_tissue", "breast_ovary"])
def split(request):
    groups, slides, _ = pool()
    return request.param, groups, slides, training.build_split(groups, slides, request.param, seed=3)


def test_arm_sizes(split):
    _, groups, _, s = split
    counts = {arm: (int((groups[c] == "outside").sum()), int((groups[c] != "outside").sum())) for arm, c in
              ((arm, training.arm_controls(s, share)) for arm, share in (("mixed_controls", 0.5), ("outside_only", 0.0), ("hospital_only", 1.0)))}
    assert counts == {"mixed_controls": (140, 140), "outside_only": (280, 0), "hospital_only": (0, 280)}
    assert len(s.train_cancers) == len(set(s.train_cancers)) == 1000


def test_held_out_type_is_in_no_training_set_and_all_of_it_is_tested(split):
    held, groups, _, s = split
    trained = np.concatenate([s.hospital_controls, s.outside_controls])
    assert held not in set(groups[trained])
    assert sorted(s.test_controls) == np.flatnonzero(groups == held).tolist()


def test_training_shares_no_slide_with_any_test_sample(split):
    _, groups, slides, s = split
    trained = set(slides[np.concatenate([s.hospital_controls, s.outside_controls, s.train_cancers])])
    tested = np.concatenate([s.test_cancers, s.test_controls, s.test_outside])
    assert not trained & set(slides[tested])
    assert (len(s.test_cancers), len(s.test_outside)) == (2000, 1000)
    assert set(groups[s.test_cancers]) == {"cancer"}


def test_arms_share_cancers_and_test_samples():
    groups, slides, x = pool()
    runs = {arm: training.run_split(x, groups, slides, ARMS[arm], "prostate", 1, training.fit_primary) for arm in ("mixed_controls", "outside_only")}
    for key in ("test_cancers", "test_controls", "test_outside", "train_cancers"):
        np.testing.assert_array_equal(runs["mixed_controls"][1][key], runs["outside_only"][1][key])


def test_changing_test_values_does_not_change_the_fitted_model():
    groups, slides, x = pool()
    s = training.build_split(groups, slides, "prostate", 1)
    changed = x.copy()
    changed[np.concatenate([s.test_cancers, s.test_controls, s.test_outside])] += 100
    rows = np.concatenate([s.train_cancers, training.arm_controls(s, 0.5)])
    y = np.arange(len(rows)) < 1000
    a, b = (training.primary().fit(m[rows], y) for m in (x, changed))
    for name in ("mean_", "scale_"):
        np.testing.assert_array_equal(getattr(a[0], name), getattr(b[0], name))
    np.testing.assert_array_equal(a[1].coef_, b[1].coef_)


def test_the_final_split_hides_no_benign_type():
    groups, slides, _ = pool()
    s = training.build_split(groups, slides, None, seed=0)
    assert set(groups[s.hospital_controls]) == {"prostate", "bone_soft_tissue", "breast_ovary"}
    assert (len(s.train_cancers), len(s.hospital_controls), len(s.outside_controls), len(s.test_controls)) == (1000, 280, 280, 0)
