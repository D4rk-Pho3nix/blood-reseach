import numpy as np

import later_rules
import loader


def test_a_low_value_is_cancer_for_a_rule_with_lower_direction():
    data = {"values": np.array([[7.0, 10.0], [8.0, 10.5]]), "probes": [loader.probe_ids_by_name()[f"hsa-{m}"] for m in ("miR-1273g-3p", "miR-1343-5p")]}
    assert (later_rules.single(data, "miR-1273g-3p") >= 0).tolist() == [True, False]
    assert (later_rules.single(data, "miR-1343-5p") >= 0).tolist() == [False, True]


def test_direction_of_the_pairs():
    all_reversed = np.array([[1.0, 2.0] * 4])
    assert np.isclose(later_rules.weighted(all_reversed)[0], 4.946646)
    assert np.isclose(later_rules.weighted(all_reversed, reverse=False)[0], later_rules.OFFSET)


def test_a_blank_value_leaves_the_sample_out():
    assert np.isnan(later_rules.weighted(np.array([[np.nan, 2.0] + [1.0, 2.0] * 3]))[0])


def test_validation_values_are_used_where_printed():
    rates = {"share": 0.77}, {"share": 0.06}
    first = later_rules.entry("miR-1273g-3p", *rates)
    assert (first["status"], first["status_training"]) == ("passed", "failed")
    assert later_rules.entry("miR-4454", *rates)["compared_with"] == "training"
