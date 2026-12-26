import numpy as np
import pytest

import multimodel
import published
import robustness


def test_recentring_moves_controls_to_the_level_and_leaves_mirbit_alone():
    names = (*robustness.CONTROLS, *published.MIRBIT_NAMES)
    ids = robustness.loader.probe_ids_by_name()
    probes = [ids[n] for n in names]
    values = np.random.default_rng(0).normal(8, 2, (30, len(names)))
    moved = robustness.recentred(values, probes)
    assert moved[:, :3].mean(1) == pytest.approx(np.full(30, robustness.LEVEL))
    calls = [published.mirbit(published.columns(v, probes, published.MIRBIT_NAMES)).tolist() for v in (values, moved)]
    assert calls[0] == calls[1]


def test_cut_keeps_the_asked_share_of_cancer_free_people_negative():
    free = np.arange(100.0)
    cut = robustness.cut_at(free)
    assert (free < cut).mean() >= robustness.SPECIFICITY
    assert (free < np.nextafter(cut, -np.inf)).mean() < robustness.SPECIFICITY or cut <= 96


def test_ceiling_on_separable_and_reversed_scores():
    free = np.arange(100.0)
    assert robustness.ceiling(free + 200, free)["sensitivity"] == 1.0
    assert robustness.ceiling(free - 200, free)["sensitivity"] == 0.0


def test_four_models_are_the_ones_with_cold_data():
    assert set(robustness.FOUR) == {*multimodel.MINUS80, "bladder"}
