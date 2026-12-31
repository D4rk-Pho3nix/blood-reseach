import numpy as np

import rebuilt
import reproduction

MODEL = {"weights": np.array([1.0, -1.0]), "low": -2.0, "high": 8.0, "cut": 5.0}


def test_the_score_gives_the_calls_of_the_saved_model():
    x = np.array([[6.0, 2.0], [4.0, 1.0], [3.0, 3.0], [9.0, 1.0]])
    assert ((rebuilt.index(MODEL, x) >= 0) == reproduction.p804_call(MODEL, x)).all()
    assert (rebuilt.index(MODEL, x) >= 0).tolist() == [True, True, False, True]


def test_a_blank_value_gives_no_score():
    assert np.isnan(rebuilt.index(MODEL, np.array([[np.nan, 1.0]])))[0]
