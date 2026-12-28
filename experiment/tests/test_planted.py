import numpy as np
import pytest

import multimodel
import planted

MODEL = multimodel.Model({"miR-a": 1.0, "miR-b": -2.0}, 0.5, "", "", "", (), "")
PROBES = ["P2", "P1", "P3"]


@pytest.fixture(autouse=True)
def names(monkeypatch):
    monkeypatch.setattr(planted.loader, "probe_ids_by_name", lambda: {"hsa-miR-a": "P1", "hsa-miR-b": "P2"})


def test_a_shift_lowers_the_score_by_the_known_amount():
    x = np.array([[1.0, 5.0, 9.0], [2.0, 4.0, 9.0]])
    before, after = (multimodel.index(MODEL, v, PROBES) for v in (x, planted.shifted(MODEL, x, PROBES, 0.5)))
    assert before.tolist() == [3.5, 0.5]
    assert np.allclose(before - after, 1.5)
    assert planted.expected_found(MODEL, x, PROBES, 0.5) == 1


def test_a_transplant_follows_probe_names_and_leaves_other_rows():
    target = np.zeros((2, 2))
    out = planted.transplanted(np.array([[1.0, 5.0, 9.0]]), PROBES, target, ["P1", "P2"], [1])
    assert out.tolist() == [[0.0, 0.0], [5.0, 1.0]]


def test_the_checks_can_fail(monkeypatch):
    monkeypatch.setattr(planted, "DRAWS", 50)
    rng = np.random.default_rng(0)
    assert not planted.no_difference(np.full(200, -1.0), 50, (0, 100), rng)["pass"]
    assert planted.no_difference(np.full(200, 1.0), 50, (0, 100), rng)["pass"]
    assert planted.known_sensitivity(np.full(200, 1.0), np.full(200, -1.0), 50, (0, 100), rng)["pass"]
    assert not planted.known_sensitivity(np.full(200, 1.0), np.full(200, 1.0), 50, (0, 100), rng)["pass"]
