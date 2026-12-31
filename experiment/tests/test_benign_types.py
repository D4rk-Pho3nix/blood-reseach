import numpy as np

import benign_types


def test_rates_are_kept_apart_by_type():
    group = np.array(["prostate"] * 3 + ["breast_ovary"] * 2 + ["outside"])
    r = benign_types.by_type(np.array([1.0, -1.0, np.nan, 1.0, 1.0, 1.0]), group)
    assert (r["prostate"]["called_cancer"], r["prostate"]["total"]) == (1, 2)
    assert (r["breast_ovary"]["called_cancer"], r["breast_ovary"]["total"]) == (2, 2)
    assert "outside" not in r


def test_overlap_counts_shared_chips_only():
    r = benign_types.overlap(np.array([1.0, -1.0, 1.0]), np.array(["a", "b", "c"]), {"a", "b", "x"})
    assert (r["shared"]["called_cancer"], r["shared"]["total"], r["other"]["total"]) == (1, 2, 1)
