import gzip
import hashlib

import numpy as np
import pytest

import loader

SERIES = """!Sample_geo_accession\t"GSM1"\t"GSM2"
!series_matrix_table_begin
"ID_REF"\t"GSM1"\t"GSM2"
"MIMAT2"\t1.5\t2.5
"MIMAT1"\t0.1\tnull
!series_matrix_table_end
"""


def never(*_):
    raise AssertionError("network or file touched before the lock was checked")


def paper(tmp_path, content="{}", lock=None):
    (tmp_path / "success.json").write_text(content)
    if lock is not None:
        (tmp_path / "success.lock").write_text(lock)
    return tmp_path


def test_gse211692_is_refused_without_a_success_lock(tmp_path):
    with pytest.raises(loader.LockError):
        loader.load("GSE211692", tmp_path / "data", paper(tmp_path), fetch=never)


def test_gse211692_is_refused_when_the_success_file_changed(tmp_path):
    with pytest.raises(loader.LockError):
        loader.load("GSE211692", tmp_path / "data", paper(tmp_path, "changed", hashlib.sha256(b"{}").hexdigest()), fetch=never)


def test_gse201359_is_refused_without_a_protocol_hash(tmp_path):
    with pytest.raises(loader.LockError):
        loader.load("GSE201359", tmp_path / "data", paper(tmp_path, lock=hashlib.sha256(b"{}").hexdigest()), fetch=never)


def test_series_matrix_is_read_as_samples_by_sorted_probes(tmp_path):
    def fetch(_, target):
        target.write_bytes(gzip.compress(SERIES.encode()))

    records, probes, values = loader.load("GSE106817", tmp_path / "data", paper(tmp_path), fetch=fetch, sources=tmp_path / "s.json")
    assert records == ["GSM1", "GSM2"]
    assert probes == ["MIMAT1", "MIMAT2"]
    assert values.dtype == np.float32
    np.testing.assert_allclose(values, [[0.1, 1.5], [np.nan, 2.5]], rtol=1e-6)


def test_download_is_recorded_with_address_size_and_checksum(tmp_path):
    body = gzip.compress(SERIES.encode())
    loader.load("GSE106817", tmp_path / "data", paper(tmp_path), fetch=lambda _, t: t.write_bytes(body), sources=tmp_path / "s.json")
    entry = loader.read_sources(tmp_path / "s.json")["GSE106817"]
    assert entry["url"].startswith("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE106nnn/GSE106817/")
    assert entry["bytes"] == len(body)
    assert entry["sha256"] == hashlib.sha256(body).hexdigest()
