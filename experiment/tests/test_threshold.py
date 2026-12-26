import numpy as np

import threshold


def test_scores_against_a_worked_example():
    truth = {(0, 0), (1, 1), (2, 2), (3, 3)}
    found = {(0, 0), (1, 1), (2, 2), (4, 5)}
    assert threshold.scores(found, truth) == {"true_repeats": 4, "repeats_found": 3, "false_links": 1, "recall": 0.75, "precision": 0.75}


def test_exact_matching_needs_equal_values_to_two_decimals():
    a = np.array([[1.001, 2.0], [3.0, 4.0]], dtype=np.float32)
    b = np.array([[3.02, 4.0], [1.0, 2.0]], dtype=np.float32)
    assert threshold.exact_pairs(a, b) == {(0, 1)}
