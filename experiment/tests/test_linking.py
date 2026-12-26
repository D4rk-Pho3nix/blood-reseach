import numpy as np
import pytest

import linking
from linking import Record


def record(series, gsm, chip=None, platform="GPL21263", label="Non-cancer control", status="cancer-free", hospital=None, material="serum"):
    return Record(series, gsm, platform, chip, label, status, hospital, material)


def profiles(**vectors):
    return {gsm: np.asarray(v, dtype=np.float32) for gsm, v in vectors.items()}


BASE = np.arange(20, dtype=np.float32)
NEAR = BASE + np.tile([0.1, -0.1], 10)
FAR = np.tile([1.0, 5.0], 10)


def test_same_chip_code_in_two_datasets_is_one_sample_linked_by_chip():
    rows = linking.merge([record("GSE1", "GSM1", "SH4YL41_Cell4"), record("GSE2", "GSM2", "SH4YL41_Cell4")], {})
    assert len(rows) == 1
    assert rows[0]["link"] == "chip"
    assert rows[0]["datasets"] == "GSE1;GSE2"
    assert rows[0]["records"] == "GSE1:GSM1;GSE2:GSM2"


def test_missing_code_and_similarity_above_threshold_is_linked_by_expression():
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4"), record("GSE2", "GSM2"), record("GSE2", "GSM3")]
    rows = linking.merge(records, profiles(GSM1=BASE, GSM2=NEAR, GSM3=FAR))
    assert [(r["records"], r["link"]) for r in rows] == [("GSE1:GSM1;GSE2:GSM2", "expression"), ("GSE2:GSM3", "none")]


def test_missing_values_do_not_block_an_expression_link():
    gap = BASE.copy()
    gap[3] = np.nan
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4"), record("GSE2", "GSM2"), record("GSE1", "GSM3", "SH4YL41_Cell1")]
    rows = linking.merge(records, profiles(GSM1=NEAR, GSM2=BASE, GSM3=gap * -1))
    assert rows[0]["records"] == "GSE1:GSM1;GSE2:GSM2"


def test_similar_records_with_different_chip_codes_stay_apart():
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4"), record("GSE2", "GSM2", "SH4YL41_Cell1")]
    assert len(linking.merge(records, profiles(GSM1=BASE, GSM2=BASE))) == 2


def test_record_without_code_on_another_platform_is_not_linkable():
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4"), record("GSE3", "GSM9", platform="GPL18941")]
    rows = linking.merge(records, profiles(GSM1=BASE, GSM9=BASE))
    assert len(rows) == 2
    assert rows[1]["link"] == "not linkable"


def test_cancer_and_cancer_free_labels_are_both_kept_and_marked_as_conflict():
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4", label="breast cancer", status="cancer"),
               record("GSE2", "GSM2", "SH4YL41_Cell4", label="Non-cancer 1", status="cancer-free")]
    row = linking.merge(records, {})[0]
    assert row["conflict"] == "yes"
    assert row["labels"] == "GSE1:breast cancer;GSE2:Non-cancer 1"


def test_hospital_comes_from_any_linked_record_and_is_unknown_when_none_prints_it():
    records = [record("GSE1", "GSM1", "SH4YL41_Cell4", hospital="Yokohama"), record("GSE2", "GSM2", "SH4YL41_Cell4"),
               record("GSE2", "GSM3", "SH4YL41_Cell1")]
    rows = linking.merge(records, {})
    assert [r["hospital"] for r in rows] == ["Yokohama", "unknown"]


def test_chip_called_exosome_and_serum_is_excluded():
    records = [record("GSE119159", "GSM1", "SH4YL41_Cell4", material="exosome"), record("GSE113740", "GSM2", "SH4YL41_Cell4"),
               record("GSE113740", "GSM3", "SH4YL41_Cell1")]
    rows = linking.merge(records, {})
    assert [r["exclusion"] for r in rows] == ["exosome/serum conflict", ""]


@pytest.mark.parametrize("raw,expected", [
    ("Non-cancer 1", "cancer-free"), ("no cancer", "cancer-free"), ("Negative prostate biopsy", "cancer-free"),
    ("benign disease in the prostate", "cancer-free"), ("Lung cancer, pre-operation", "cancer"),
    ("bone and soft tissue sarcomas", "cancer"), ("intraparenchymal brain tumors", "cancer"),
    ("extraparenchymal brain tumor and benign disease in the brain", "mixed"), ("AD", "other")])
def test_status_from_printed_label(raw, expected):
    assert linking.status(raw) == expected
