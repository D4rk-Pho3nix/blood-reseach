import tables


def test_counts_and_percentages_are_written_from_the_counts():
    r = {"called_cancer": 16, "total": 398, "interval": [0.0232, 0.0645]}
    assert tables.cell(r) == "16/398 (4.0%; 2.3 to 6.5%)"


def test_audit_section_replaces_itself_and_keeps_the_rest(tmp_path):
    path = tmp_path / "tables.md"
    path.write_text("### main\n\n| a |\n")
    tables.store(path, "first")
    tables.store(path, "second")
    text = path.read_text()
    assert text.startswith("### main") and "second" in text and "first" not in text and text.count(tables.MARK) == 1


def test_dataset_group_counts_add_up_to_the_series():
    shares = tables.read("accounting")["datasets"]
    for d in tables.DATASETS:
        assert sum(int(n.replace(",", "")) for n in d.groups.split(" / ")) == shares[d.series]["samples"], d.series
