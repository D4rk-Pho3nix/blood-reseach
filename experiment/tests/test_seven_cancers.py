import numpy as np
import pytest

import seven_cancers


def made_up():
    rng = np.random.default_rng(1)
    sizes = [(n, k, 230) for n, wanted in enumerate(seven_cancers.CANCERS) for k in wanted] + [(n, "free", m + 50) for n, m in enumerate(seven_cancers.CONTROLS)]
    sets, kinds = (np.concatenate([[row[i]] * row[2] for row in sizes]) for i in (0, 1))
    values = rng.normal(size=(len(kinds), 4)) + 5 * (kinds != "free")[:, None]
    return {"chip": np.arange(len(kinds)).astype(str), "set": sets.astype(int), "kind": kinds, "values": values}


def test_the_draw_has_the_printed_size_and_no_repeated_sample():
    s = made_up()
    draw = seven_cancers.drawn(s, 0)
    assert len(set(draw)) == len(draw) == 2816 and (s["kind"][draw] == "free").sum() == 1408


def test_samples_with_a_blank_value_are_not_drawn():
    s = made_up()
    s["values"][:10] = np.nan
    assert not set(range(10)) & set(seven_cancers.drawn(s, 0))


def test_the_index_of_the_draw_runs_from_zero_to_ten():
    s = made_up()
    draw = seven_cancers.drawn(s, 0)
    index = seven_cancers.rebuilt.index(seven_cancers.fit(s, draw), s["values"][draw]) + seven_cancers.CUT
    assert index.min() == pytest.approx(0) and index.max() == pytest.approx(10)
    assert index[s["kind"][draw] != "free"].mean() > index[s["kind"][draw] == "free"].mean()


def test_weighted_mean():
    assert seven_cancers.weighted([1.0, 0.5], [1, 3]) == 0.625
