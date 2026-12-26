import json

import pytest

import results
from settings import ARMS, HELD_OUT, SEEDS
from training import unit_name


@pytest.fixture
def units(tmp_path):
    folder = tmp_path / "units"
    folder.mkdir()
    for a, arm in enumerate(ARMS):
        for h, held in enumerate(HELD_OUT):
            for seed in SEEDS:
                (folder / f"{unit_name('logistic', arm, held, seed)}.json").write_text(json.dumps({"balanced_accuracy": a + h / 10 + seed / 1000}))
    return folder


def test_twenty_values_per_type_in_seed_order(units, tmp_path):
    results.write_results(units, tmp_path / "results")
    saved = json.loads((tmp_path / "results/outside_only.json").read_text())
    arm = list(ARMS).index("outside_only")
    assert saved["method"] == "outside_only"
    assert set(saved["runs"]) == set(HELD_OUT)
    for h, held in enumerate(HELD_OUT):
        assert saved["runs"][held]["balanced_accuracy"] == pytest.approx([arm + h / 10 + s / 1000 for s in SEEDS])


def test_missing_unit_is_named_and_nothing_is_written(units, tmp_path):
    missing = unit_name("logistic", "mixed_controls", "prostate", 7)
    (units / f"{missing}.json").unlink()
    with pytest.raises(FileNotFoundError, match=missing):
        results.write_results(units, tmp_path / "results")
    assert not (tmp_path / "results").exists()


def test_a_foreign_json_file_is_refused(units, tmp_path):
    (tmp_path / "results").mkdir()
    (tmp_path / "results/extra.json").write_text("{}")
    with pytest.raises(ValueError, match="extra.json"):
        results.write_results(units, tmp_path / "results")
