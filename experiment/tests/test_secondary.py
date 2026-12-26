import numpy as np
import pytest

import secondary
import training
from test_training import pool


@pytest.mark.parametrize("algorithm", ["forest", "boosting", "coral", "groupdro"])
def test_secondary_algorithms_use_the_samples_of_the_primary_algorithm(algorithm, monkeypatch):
    groups, slides, x = pool()
    monkeypatch.setitem(secondary.FITS, algorithm, lambda seed: training.fit_primary)
    first = training.run_split(x, groups, slides, 0.5, "prostate", 2, training.fit_primary)[1]
    other = secondary.run(algorithm, x, groups, slides, 0.5, "prostate", 2)[1]
    for key in ("train_cancers", "train_controls", "test_cancers", "test_controls", "test_outside"):
        np.testing.assert_array_equal(first[key], other[key])


@pytest.mark.parametrize("share", [0.0, 1.0])
def test_coral_is_not_applicable_with_one_control_source(share):
    groups, slides, x = pool()
    result = secondary.run("coral", x, groups, slides, share, "prostate", 2)
    assert result["status"] == "not applicable"
    assert "one source" in result["reason"]
    assert "balanced_accuracy" not in result


def test_coral_gives_the_outside_controls_the_covariance_of_the_hospital_controls():
    rng = np.random.default_rng(0)
    outside, hospital = rng.normal(size=(4000, 3)), rng.normal(size=(4000, 3)) @ np.array([[30, 0, 0], [15, 30, 0], [0, 0, 60.0]])
    moved = secondary.aligned(outside * 30, hospital)
    np.testing.assert_allclose(np.cov(moved.T), np.cov(hospital.T), atol=30)
    np.testing.assert_allclose(moved.mean(0), (outside * 30).mean(0), atol=1e-6)


def test_groupdro_lowers_the_worst_group_loss():
    rng = np.random.default_rng(0)
    n = {"cancer": 1000, "outside": 260, "hospital": 20}
    centres = {"cancer": (1, 1), "outside": (-1, 1), "hospital": (1.2, -0.5)}
    x = np.concatenate([rng.normal(centres[g], 1.0, size=(k, 2)) for g, k in n.items()])
    y = np.arange(len(x)) < 1000
    from_hospital = np.arange(len(x)) >= 1260
    masks = (y, ~y & ~from_hospital, from_hospital)

    def worst(model):
        p = model.predict_proba(x)[:, 1]
        loss = -np.log(np.where(y, p, 1 - p))
        return max(loss[m].mean() for m in masks)

    robust = worst(secondary.GroupDRO().fit(x, y, from_hospital))
    assert robust < 0.65
    assert robust < worst(training.fit_primary(x, y, from_hospital)) - 0.1


def test_the_211_mirnas_come_from_training_samples_only():
    rng = np.random.default_rng(0)
    x = rng.normal(0, 0.1, size=(50, 400)) + np.arange(400) / 40
    train, extreme = x[:30], x.copy()
    extreme[30:, :100] = 1000
    chosen = secondary.top_mirnas(extreme[:30])
    assert chosen.tolist() == secondary.top_mirnas(train).tolist()
    assert min(chosen) >= 189


def test_fewer_than_211_when_not_enough_exceed_the_mean():
    x = np.tile(np.r_[np.full(10, 9.0), np.full(300, 1.0)], (5, 1))
    assert secondary.top_mirnas(x).tolist() == list(range(10))


@pytest.mark.parametrize("share,expected", [(0.10, 28), (0.25, 70), (0.50, 140), (0.75, 210)])
def test_control_share_counts(share, expected):
    groups, slides, _ = pool()
    controls = training.arm_controls(training.build_split(groups, slides, "prostate", 0), share)
    assert int((groups[controls] != "outside").sum()) == expected
    assert len(controls) == 280


def test_shuffled_label_gate():
    assert secondary.shuffle_gate({"prostate": 0.51, "breast_ovary": 0.46}) == []
    assert secondary.shuffle_gate({"prostate": 0.56, "breast_ovary": 0.44}) == ["breast_ovary", "prostate"]
