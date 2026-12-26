import hashlib

import numpy as np
import pytest

import final_test
import loader


def never(*_):
    raise AssertionError("gene values requested before the checks passed")


def sealed(tmp_path, protocol="protocol", lock=None):
    (tmp_path / "final-test-protocol.md").write_text(protocol)
    if lock is not None:
        (tmp_path / "final-test-protocol.lock").write_text(hashlib.sha256(lock.encode()).hexdigest() + "\n")
    return {"paper": tmp_path, "data": tmp_path / "data", "out": tmp_path / "out", "fetch": never}


def test_the_final_test_is_refused_without_a_stored_hash(tmp_path):
    with pytest.raises(loader.LockError, match="missing"):
        final_test.run(**sealed(tmp_path))


def test_the_final_test_is_refused_when_the_protocol_changed(tmp_path):
    with pytest.raises(loader.LockError, match="does not match"):
        final_test.run(**sealed(tmp_path, "protocol, edited", lock="protocol"))


def test_a_second_run_is_refused_and_the_first_result_stays(tmp_path):
    places = sealed(tmp_path, lock="protocol")
    first = tmp_path / "out/final-test.json"
    first.parent.mkdir()
    first.write_text('{"first": 1}')
    with pytest.raises(final_test.AlreadyRun):
        final_test.run(**places)
    assert first.read_text() == '{"first": 1}'


@pytest.mark.parametrize("cancers, controls, expected", [
    (80, 3, ["disease signal"]),
    (78, 4, ["disease signal"]),
    (77, 4, ["inconclusive"]),
    (78, 5, ["inconclusive"]),
    (70, 10, ["inconclusive"]),
    (32, 0, ["poor detection"]),
    (33, 0, ["inconclusive"]),
    (87, 33, ["high false positives"]),
    (87, 32, ["inconclusive"]),
    (30, 35, ["poor detection", "high false positives"]),
])
def test_marks_at_their_limits(cancers, controls, expected):
    assert final_test.marks(cancers, controls) == expected


def made_up(fill=5.0):
    gsm = [s.gsm for s in final_test.samples()]
    return gsm, ["P1", "P2"], np.full((len(gsm), 2), fill, dtype=np.float32)


def above(limit, training=()):
    return {"m": final_test.Locked("made-up model", ["P2"], lambda x: x[:, 0] >= limit, set(training))}


def test_yokohama_and_kanagawa_are_reported_apart():
    gsm, probes, values = made_up()
    places = np.array([s.group for s in final_test.samples()])
    values[places == "kanagawa_cancers", 1] = 9
    values[np.flatnonzero(places == "yokohama_cancers")[:80], 1] = 9
    values[np.flatnonzero(places == "yokohama_controls")[:3], 1] = 9
    result = final_test.evaluate(gsm, probes, values, above(8))[0]["models"]["m"]
    counts = {g: (result[g]["called_cancer"], result[g]["total"]) for g in ("yokohama_cancers", "yokohama_controls", "kanagawa_cancers")}
    assert counts == {"yokohama_cancers": (80, 87), "yokohama_controls": (3, 50), "kanagawa_cancers": (41, 41)}
    assert result["marks"] == ["disease signal"]


def test_an_undetected_signal_counts_as_the_value_geo_states_and_is_counted():
    gsm, probes, values = made_up()
    values[0, 1] = np.nan
    seen = {}
    model = final_test.Locked("made-up model", ["P2"], lambda x: seen.update(x=x) or x[:, 0] > 1, set())
    result = final_test.evaluate(gsm, probes, values, {"m": model})[0]["models"]["m"]
    assert seen["x"][0, 0] == np.float32(0.1)
    assert sum(result["undetected_values"].values()) == 1


@pytest.mark.parametrize("probes, fill, message", [(["P1", "P3"], 5.0, "P2"), (["P1", "P2"], 4000.0, "log2")])
def test_a_missing_probe_or_a_linear_scale_stops_before_any_call(probes, fill, message):
    gsm, _, values = made_up(fill)
    model = final_test.Locked("made-up model", ["P2"], never, set())
    with pytest.raises(ValueError, match=message):
        final_test.evaluate(gsm, probes, values, {"m": model})


def test_a_shared_chip_stops_the_run():
    with pytest.raises(ValueError, match="shared"):
        final_test.shared_samples(above(8, training=[final_test.samples()[0].chip]))
    assert final_test.shared_samples(above(8, training=["SH00000_Cell1"])) == {"m": 0}


def test_a_changed_or_unlisted_file_is_refused(tmp_path):
    for name in ("a", "b"):
        (tmp_path / name).write_text(name)
    listed = f"| `a` | `{hashlib.sha256(b'a').hexdigest()}` |"
    final_test.require_files(listed, ["a"], tmp_path)
    with pytest.raises(loader.LockError, match="b"):
        final_test.require_files(listed, ["a", "b"], tmp_path)
    (tmp_path / "a").write_text("edited")
    with pytest.raises(loader.LockError, match="a"):
        final_test.require_files(listed, ["a"], tmp_path)


def test_the_context_is_stated_next_to_the_numbers():
    result = final_test.evaluate(*made_up(), above(8))[0]
    assert result["primary"] == "mirbit"
    text = " ".join(result["notes"].values())
    for part in ("10.1002/cam4.70338", "Apr 2017 to Nov 2018", "Dec 2018 to Feb 2019", "could not be identified"):
        assert part in text
