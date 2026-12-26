import json
import os
import time
from pathlib import Path

import numpy as np

from settings import MEMORY_LIMIT_GB

PAGE = os.sysconf("SC_PAGE_SIZE")


def _parent_and_resident(pid):
    try:
        stat = Path(f"/proc/{pid}/stat").read_text().rsplit(")", 1)[1].split()
        return int(stat[1]), int(stat[21]) * PAGE
    except (FileNotFoundError, ProcessLookupError):
        return None


def tree_memory_gb():
    table = {int(p): row for p in os.listdir("/proc") if p.isdigit() and (row := _parent_and_resident(p))}
    members, frontier = set(), {os.getpid()}
    while frontier:
        members |= frontier
        frontier = {pid for pid, (parent, _) in table.items() if parent in frontier} - members
    return sum(table[pid][1] for pid in members if pid in table) / 1e9


def peak_memory_gb():
    line = next(l for l in Path("/proc/self/status").read_text().splitlines() if l.startswith("VmHWM"))
    return int(line.split()[1]) * 1024 / 1e9


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".part")
    temporary.write_text(json.dumps(value, indent=1))
    os.replace(temporary, path)


def read_json(path):
    return json.loads(Path(path).read_text())


def write_arrays(path, arrays):
    temporary = path.with_name(path.name + ".part")
    with open(temporary, "wb") as f:
        np.savez_compressed(f, **arrays)
    os.replace(temporary, path)


def _log(progress, **entry):
    with open(progress, "a") as f:
        f.write(json.dumps({"t": round(time.time(), 1), **entry}) + "\n")


def run_batch(units, run_unit, folder, progress, memory_gb=tree_memory_gb):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    pending = [u for u in units if not (folder / f"{u}.json").exists()]
    for position, unit in enumerate(pending):
        used = memory_gb()
        if used >= MEMORY_LIMIT_GB:
            _log(progress, event="stopped", unit=unit, reason=f"memory {used:.2f} GB reached the {MEMORY_LIMIT_GB:g} GB limit")
            return False
        start = time.time()
        result = run_unit(unit)
        metrics, arrays = result if isinstance(result, tuple) else (result, None)
        if arrays:
            write_arrays(folder / f"{unit}.npz", arrays)
        write_json(folder / f"{unit}.json", metrics)
        seconds = time.time() - start
        _log(progress, event="done", unit=unit, seconds=round(seconds, 2), peak_gb=round(peak_memory_gb(), 2))
        if position == 0:
            _log(progress, event="estimate", units=len(pending), unit_seconds=round(seconds, 2),
                 peak_gb=round(peak_memory_gb(), 2), total_seconds=round(seconds * len(pending), 1))
    return True
