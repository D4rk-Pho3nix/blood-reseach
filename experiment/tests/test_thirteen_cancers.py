import numpy as np

import thirteen_cancers


def test_signal_scale_and_constant():
    values = np.log2(np.array([[1000.0, 1000.0, 100.0, 10.0], [100.0, 100.0, 10.0, 100.0]]))
    assert np.allclose(thirteen_cancers.score(values), [0.601681, -2.877547], atol=2e-3)


def test_a_blank_value_gives_no_call():
    assert np.isnan(thirteen_cancers.score(np.array([[np.nan, 5.0, 5.0, 5.0]])))[0]


def test_on_the_logarithmic_scale_nothing_could_be_called():
    positive = sum(w for w in thirteen_cancers.WEIGHTS.values() if w > 0)
    assert 20 * positive + thirteen_cancers.CONSTANT < 0
