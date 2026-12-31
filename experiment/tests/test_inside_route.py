import numpy as np

import inside_route
import loader
import published


def test_votes_agree_with_the_published_calls():
    rng = np.random.default_rng(0)
    x = rng.normal(size=(200, 8))
    ids = loader.probe_ids_by_name()
    data = {"values": x, "probes": [ids[n] for n in published.MIRBIT_NAMES]}
    total, called = inside_route.votes(data), published.mirbit(x)
    assert called[total > 2].all() and not called[total < 2].any()


def test_a_blank_value_gives_no_result():
    ids = loader.probe_ids_by_name()
    x = np.ones((1, 8))
    x[0, 3] = np.nan
    assert np.isnan(inside_route.votes({"values": x, "probes": [ids[n] for n in published.MIRBIT_NAMES]})).all()
