import numpy as np

import accounting


def test_unmatched_samples_get_a_reason_and_nothing_is_lost():
    result = accounting.reconcile({"a", "b", "c"}, {"b", "c", "d"}, {"b", "c", "d"})
    assert result == {"audit": 3, "experiment": 3, "both": 2, "audit_only_not_in_GSE211692": 1, "audit_only_other": 0, "experiment_only": 1}


def test_worst_case_counts_blanks_as_the_least_favourable_call():
    r = {"called_cancer": 16, "total": 398, "left_out_blank": 2}
    assert accounting.with_blanks(r, True)["called_cancer"] == 18
    assert accounting.with_blanks(r, False)["called_cancer"] == 16
    assert accounting.with_blanks(r, True)["total"] == 400


def test_calls_are_counted_inside_and_outside_the_datasets_of_a_model():
    result = accounting.split_by_membership(np.array(["a", "b", "c"]), np.array([1.0, -1.0, 0.0]), {"a", "b"})
    assert (result["in the datasets"]["called_cancer"], result["in the datasets"]["total"]) == (1, 2)
    assert (result["outside them"]["called_cancer"], result["outside them"]["total"]) == (1, 1)
