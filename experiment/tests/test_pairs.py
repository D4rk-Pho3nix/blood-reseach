import numpy as np
import pytest

import pairs


def test_pair_with_the_better_worst_source_ranks_first():
    separation = np.array([[0.9, 0.1], [0.6, 0.5]])
    assert pairs.rank(separation).tolist() == [1, 0]


def test_worst_source_counts_even_when_the_average_is_better():
    assert pairs.rank(np.array([[0.9, 0.3], [0.6, 0.5]])).tolist() == [1, 0]


def test_chosen_pairs_share_no_mirna():
    ranked = [(0, 1), (1, 2), (3, 0), (2, 3), (4, 5), (5, 6), (6, 7), (8, 9), (10, 11)]
    assert pairs.distinct_pairs(ranked, 4) == [(0, 1), (2, 3), (4, 5), (6, 7)]


@pytest.mark.parametrize("votes,cancer", [((1, 1, 0, 0), True), ((0, 0, 1, 1), False), ((0, 1, 1, 1), True), ((1, 0, 0, 0), False)])
def test_majority_vote_and_tie_follows_the_top_pair(votes, cancer):
    x = np.array([[v for vote in votes for v in ((2.0, 1.0) if vote else (1.0, 2.0))]])
    assert pairs.call(x, [(0, 1), (2, 3), (4, 5), (6, 7)]).tolist() == [cancer]


def test_pairs_are_chosen_from_training_samples_only():
    rng = np.random.default_rng(0)
    x = rng.normal(8, 1, size=(300, 20))
    x[:100, 3] += 6
    source = np.repeat(["cancer", "Yokohama", "prostate"], 100)
    train = np.r_[0:60, 100:160, 200:260]
    changed = x.copy()
    changed[np.setdiff1d(np.arange(300), train)] = rng.normal(8, 9, size=(120, 20))
    first = pairs.fit(x[train], source[train])
    assert first == pairs.fit(changed[train], source[train])
    assert first[0][0] == 3
