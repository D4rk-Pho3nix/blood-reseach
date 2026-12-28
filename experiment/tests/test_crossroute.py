import numpy as np
import pytest

import crossroute


def test_the_gap_matches_a_published_example():
    r = crossroute.gap((56, 70), (48, 80))
    assert r["difference"] == pytest.approx(0.2)
    assert r["interval"] == pytest.approx([0.0524, 0.3339], abs=1e-4)


def test_the_overlap_is_common_to_both_groups():
    assert crossroute.overlap(np.array([0.0, 1.0, 5.0]), np.array([2.0, 9.0, np.nan]), 0) == (2.0, 5.0)


def test_age_groups_keep_edges_and_unknown_ages():
    r = crossroute.by_age_and_sex(np.array([1.0, -1.0, 1.0, 1.0]), np.array([True, True, False, False]), np.array([59.0, 60.0, 70.0, np.nan]))
    assert (r["all"]["total"], r["below 60"]["total"], r["60 to 69"]["called_cancer"], r["70 and older"]["total"]) == (4, 1, 0, 1)
    assert r["women"]["total"] == 2
    assert r["women, below 60"] is None


def test_printed_formulas_have_the_stated_size():
    assert len(crossroute.PRINTED) == 13
    assert all(len(w) == int(n.rstrip("ab")) for n, (w, _) in crossroute.PRINTED.items())
