import published_transfers


def area(value, low, high):
    return {"auc": value, "interval": [low, high]}


def test_a_signal_counts_only_with_the_same_clear_direction_in_both_routes():
    low, high, weak, wide = area(0.1, 0.05, 0.2), area(0.9, 0.8, 0.95), area(0.55, 0.52, 0.58), area(0.7, 0.45, 0.9)
    assert published_transfers.in_both(low, area(0.3, 0.2, 0.4)) and published_transfers.in_both(high, high)
    assert not any(published_transfers.in_both(a, b) for a, b in ((low, high), (low, weak), (high, wide), (weak, weak)))
