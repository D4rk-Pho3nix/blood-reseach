import numpy as np

import twelve_markers


def separable(n=200):
    rng = np.random.default_rng(1)
    y = np.arange(n) % 2 == 0
    return rng.normal(size=(n, len(twelve_markers.MARKERS))) + 3 * y[:, None], y


def test_a_blank_value_gives_no_result_and_the_threshold_is_zero():
    x, y = separable()
    model = twelve_markers.fit(x, y)
    x[0, 3] = np.nan
    s = twelve_markers.scores(model, x)
    assert np.isnan(s[0]) and not np.isnan(s[1:]).any()
    assert ((s[1:] >= 0) == (model.predict_proba(x[1:])[:, 1] >= twelve_markers.THRESHOLD)).all()


def test_samples_after_surgery_and_blank_samples_do_not_train():
    names = [f"hsa-{m}" for m in twelve_markers.MARKERS]
    ids = twelve_markers.published.loader.probe_ids_by_name()
    values = np.ones((4, len(names)))
    values[3, 0] = np.nan
    label = np.array(["Lung cancer, pre-operation", "Lung cancer, post-operation", "Non-cancer control", "Non-cancer control"])
    x, y = twelve_markers.training_rows({"values": values, "probes": [ids[n] for n in names], "label": label})
    assert y.tolist() == [True, False]


def test_entry_fails_when_one_value_is_off():
    data = {"label": np.array(["breast cancer"] * 10 + ["non-cancer"] * 10)}
    s = np.array([1.0] * 9 + [-1.0] + [-1.0] * 10)
    assert twelve_markers.entry(data, s, (0.9, 1.0))["passed"]
    assert not twelve_markers.entry(data, s, (0.95, 1.0))["passed"]
