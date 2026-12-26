import numpy as np
import pytest

import audit


def sample(chip, hospital="Yokohama", benign="", calls=(False,), status="cancer-free"):
    return audit.Scored(chip, status, hospital, benign, tuple(calls))


def test_sample_with_three_copies_is_counted_once_and_differing_calls_are_reported():
    scored = [sample("c1", calls=(True, False, True)), sample("c2", calls=(False,))]
    result = audit.rate_table(scored)
    assert result["sources"]["Yokohama"]["total"] == 2
    assert result["sources"]["Yokohama"]["called_cancer"] == 1
    assert result["samples_with_differing_calls"] == 1


@pytest.mark.parametrize("hits,total,low,high", [(0, 10, 0.0, 0.3085), (5, 10, 0.1871, 0.8129), (10, 10, 0.6915, 1.0)])
def test_exact_interval_against_published_clopper_pearson_values(hits, total, low, high):
    assert audit.exact_interval(hits, total) == pytest.approx((low, high), abs=1e-4)


def test_permutation_p_value_is_small_when_output_follows_the_source():
    source = np.repeat([True, False], 50)
    linked = audit.permutation_test(source.copy(), source, permutations=2000, seed=0)
    unlinked = audit.permutation_test(np.tile([True, False], 50), source, permutations=2000, seed=0)
    assert linked["p"] < 0.001
    assert unlinked["p"] > 0.5
    assert linked["permutations"] == 2000


def test_confounder_test_cannot_run_when_every_cancer_has_one_source():
    scored = [sample("a", "cancer hospital", status="cancer"), sample("b", "cancer hospital", status="cancer"),
              sample("c"), sample("d", "cancer hospital")]
    result = audit.confounder_status(scored)
    assert result["status"] == "cannot run"
    assert "cancer hospital" in result["reason"]
    assert "p" not in result


def test_rates_are_repeated_without_training_samples():
    scored = [sample("a", calls=(True,)), sample("b"), sample("c"), sample("d", "cancer hospital", calls=(True,))]
    result = audit.without_training(scored, {"a", "x"})
    assert result["overlap"] == 1
    assert result["rates"]["sources"]["Yokohama"] == {"called_cancer": 0, "total": 2, "share": 0.0, "interval": pytest.approx([0.0, 0.8419], abs=1e-4)}
