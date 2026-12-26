import numpy as np

import reproduction


def test_t_statistic_against_a_hand_worked_example():
    x = np.array([[2.0], [4.0], [6.0], [1.0], [2.0], [3.0]])
    cancer = np.array([True, True, True, False, False, False])
    assert reproduction.t_statistics(x, cancer)[0].round(4) == 1.5492


def test_combat_removes_a_dataset_shift_and_keeps_the_order_inside_it():
    rng = np.random.default_rng(0)
    x = rng.normal(size=(400, 50)).astype(np.float32) + np.linspace(0, 5, 50, dtype=np.float32)
    batch = np.repeat(["a", "b"], 200)
    x[200:] += rng.normal(3, 0.3, size=50).astype(np.float32)
    out, _ = reproduction.combat(x, batch)
    assert np.abs(out[:200].mean(0) - out[200:].mean(0)).max() < 0.3
    assert (np.argsort(out[200:, 7]) == np.argsort(x[200:, 7])).all()
