import numpy as np

import ceiling


def test_ceiling_is_one_when_separated_and_half_when_reversed():
    low, high = np.array([1.0, 2.0]), np.array([3.0, 4.0])
    assert ceiling.ceiling(high, low) == 1.0
    assert ceiling.ceiling(low, high) == 0.5
