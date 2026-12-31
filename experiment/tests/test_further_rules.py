import numpy as np

import further_rules


def test_more_than_half_of_the_pairs_must_be_reversed():
    kept = np.array([[True, True, True, False, False], [True, True, False, False, False], [True, True, True, True, False]])
    assert further_rules.majority(kept).tolist() == [False, True, False]
    assert further_rules.at_most_three_kept(kept).tolist() == [True, True, False]


def test_a_blank_value_leaves_the_sample_out():
    inputs = np.array([[5.0, 4.0], [4.0, 5.0], [np.nan, 5.0]])
    s = further_rules.vote(inputs, further_rules.majority)
    assert s[0] < 0 < s[1] and np.isnan(s[2])


def test_rules_have_the_printed_size():
    assert len(further_rules.PAIRS["five pairs, glioma"]) == 5
    assert len(further_rules.PAIRS["thirteen pairs, ovary"]) == 13
    assert len({m for p in further_rules.PAIRS["thirteen pairs, ovary"] for m in p}) == 20


def test_bounds_for_a_mixed_group():
    assert further_rules.bounds(0, 93, 51) == [0, 0]
    assert further_rules.bounds(60, 93, 51) == [18, 51]
