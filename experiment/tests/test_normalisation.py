import numpy as np

import normalisation


def test_mapping_keeps_the_order_and_takes_the_target_values():
    target = np.array([1.0, 2.0, 10.0])
    out = normalisation.mapped(np.array([[5.0, 7.0, 6.0], [3.0, 3.0, 9.0]]), target)
    assert out[0].tolist() == [1.0, 10.0, 2.0]
    assert out[1].tolist() == [1.5, 1.5, 10.0]


def test_reading_follows_the_plan():
    high, low, middle = ({"interval": q} for q in ([0.9, 1.0], [0.0, 0.2], [0.3, 0.7]))
    assert "does not explain" in normalisation.reading(high, low)
    assert "explains the missed" in normalisation.reading(high, high)
    assert "cannot be excluded" in normalisation.reading(high, middle)


def test_a_slide_counts_once():
    r = normalisation.slide_rate(np.array([1.0, -1.0, -2.0, np.nan]), np.array(["a", "a", "b", "c"]))
    assert (r["called_cancer"], r["total"]) == (1, 2)
