import numpy as np

import surgery


def test_groups_of_the_second_dataset_are_counted_apart():
    data = {"label": np.array(["UC", "UC", "HV", "DM"])}
    r = surgery.second_dataset(data, {"x": np.array([1.0, np.nan, -1.0, 1.0])})["x"]
    assert [(r[g]["called_cancer"], r[g]["total"], r[g]["left_out_blank"]) for g in surgery.GROUPS] == [(1, 1, 1), (0, 1, 0), (1, 1, 0)]


def test_slides_are_the_part_before_the_cell():
    assert surgery.slides(["SH1_Cell1", "SH1_Cell2", "SH2_Cell1"]) == {"SH1", "SH2"}
