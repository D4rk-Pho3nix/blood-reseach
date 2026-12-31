import slide_series


def test_the_series_decides_the_part():
    assert slide_series.split(["SH3XY14_Cell1", "SH3YW02_Cell1", "SH3Z517_Cell4"]).tolist() == ["early", "late", "late"]
