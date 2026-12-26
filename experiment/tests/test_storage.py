import numpy as np
import pytest

import storage


@pytest.mark.parametrize("cold, warm, expected", [
    ((2, 74), (1200, 1206), "supported"),
    ((72, 74), (1200, 1206), "contradicted"),
    ((37, 74), (1200, 1206), "inconclusive"),
    ((2, 74), (600, 1206), "inconclusive"),
])
def test_primary_mark(cold, warm, expected):
    assert storage.primary_mark([(warm, cold), (warm, cold)]) == expected


def test_support_needs_the_single_month_too():
    assert storage.primary_mark([((1200, 1206), (2, 74)), ((170, 175), (20, 55))]) == "inconclusive"


def test_group_and_scan_month_come_from_printed_fields():
    assert storage.group_of("TR_B: BH-001") == "breast_cancer_minus80"
    assert storage.group_of("TS_N: M001") == ""
    assert storage.month_of("GSM1_SH46528_Cell4_20150130_1601_1Color.txt.gz") == "201501"
    assert storage.month_of("GSM1_SH3XA01.txt.gz") == ""


def test_a_sample_with_a_blank_is_left_out_and_counted():
    x = np.array([[1.0], [np.nan], [3.0]])
    result = storage.rate(lambda y: y[:, 0] > 2, x, np.array([True, True, True]))
    assert (result["called_cancer"], result["total"], result["left_out_blank"]) == (1, 2, 1)
