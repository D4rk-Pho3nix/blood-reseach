import numpy as np
import pytest

import published


@pytest.mark.parametrize("votes,cancer", [
    ((1, 1, 1, 1), True), ((0, 1, 1, 1), True), ((1, 0, 0, 0), False), ((0, 0, 0, 0), False),
    ((1, 1, 0, 0), True), ((1, 0, 1, 0), True), ((1, 0, 0, 1), True),
    ((0, 0, 1, 1), False), ((0, 1, 0, 1), False), ((0, 1, 1, 0), False)])
def test_mirbit_majority_and_tie_goes_to_the_side_with_rule_one(votes, cancer):
    values = np.array([[2.0 if v else 0.0, 1.0] for v in votes], dtype=np.float32).reshape(1, 8)
    names = [name for rule in published.MIRBIT_RULES for name in rule]
    assert published.mirbit(values, names).tolist() == [cancer]


def test_lung_index_of_exactly_zero_means_cancer():
    assert published.lung_call(np.array([0.0, -1e-6, 1e-6])).tolist() == [True, False, True]


def test_lung_index_uses_the_printed_formula():
    index = published.lung_index(np.array([[5.0, 1.0]]), ["hsa-miR-1268b", "hsa-miR-6075"])
    assert index[0] == pytest.approx(0.98784, abs=1e-6)


@pytest.mark.parametrize("own,expected", [
    ((0.99, 0.95), "failed"), ((0.95, 0.99), "failed"), ((0.96, 0.99), "passed"), ((0.99, 0.96), "passed"), ((0.959, 0.99), "failed")])
def test_gate_allows_a_miss_of_three_points_on_either_measure(own, expected):
    assert published.gate((0.99, 0.99), own) == expected


def test_reconstructions_carry_the_word_and_their_unprinted_choices():
    record = published.reconstruction_record("p804", (0.99, 0.99), (0.98, 0.99))
    assert "reconstruction" in record["name"]
    assert record["status"] == "passed"
    assert len(record["unprinted_choices"]) >= 1
