import json

import guard


def lines(path):
    return [json.loads(line) for line in path.read_text().splitlines()]


def batch(tmp_path, units, run_unit, memory_gb=lambda: 1.0):
    return guard.run_batch(units, run_unit, tmp_path / "units", tmp_path / "progress.jsonl", memory_gb=memory_gb)


def test_no_unit_starts_at_six_gigabytes_and_the_reason_is_recorded(tmp_path):
    readings = iter([1.0, 1.0, 6.0])
    started = []

    def run_unit(name):
        started.append(name)
        return {"value": 1}

    batch(tmp_path, ["a", "b", "c"], run_unit, memory_gb=lambda: next(readings, 6.0))

    assert "c" not in started
    assert (tmp_path / "units" / "a.json").exists()
    last = lines(tmp_path / "progress.jsonl")[-1]
    assert last["event"] == "stopped"
    assert "6 GB" in last["reason"]


def test_first_unit_is_timed_and_estimate_recorded_before_the_second(tmp_path):
    seen = {}

    def run_unit(name):
        seen[name] = lines(tmp_path / "progress.jsonl") if (tmp_path / "progress.jsonl").exists() else []
        return {"value": 1}

    batch(tmp_path, [f"u{i}" for i in range(180)], run_unit)

    estimate = [e for e in seen["u1"] if e["event"] == "estimate"]
    assert len(estimate) == 1
    assert estimate[0]["units"] == 180
    assert {"unit_seconds", "peak_gb", "total_seconds"} <= set(estimate[0])


def test_every_finished_unit_has_one_progress_line(tmp_path):
    batch(tmp_path, ["a", "b", "c"], lambda name: {"value": 1})
    done = [e["unit"] for e in lines(tmp_path / "progress.jsonl") if e["event"] == "done"]
    assert done == ["a", "b", "c"]


def test_restart_runs_only_the_missing_units(tmp_path):
    units = [f"u{i}" for i in range(180)]
    batch(tmp_path, units[:50], lambda name: {"value": 1})
    before = {p.name: (p.read_bytes(), p.stat().st_mtime_ns) for p in (tmp_path / "units").iterdir()}
    ran = []

    batch(tmp_path, units, lambda name: ran.append(name) or {"value": 2})

    assert len(ran) == 130
    assert before == {n: ((tmp_path / "units" / n).read_bytes(), (tmp_path / "units" / n).stat().st_mtime_ns) for n in before}


def test_half_written_result_does_not_count_as_finished(tmp_path):
    class Killed(BaseException):
        pass

    class DiesWhileWriting(dict):
        def items(self):
            raise Killed

    try:
        batch(tmp_path, ["a"], lambda name: DiesWhileWriting(value=1))
    except Killed:
        pass
    ran = []
    batch(tmp_path, ["a"], lambda name: ran.append(name) or {"value": 1})
    assert ran == ["a"]
    assert json.loads((tmp_path / "units" / "a.json").read_text()) == {"value": 1}
