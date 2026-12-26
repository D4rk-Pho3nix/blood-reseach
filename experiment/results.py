import sys

import guard
from settings import ARMS, HELD_OUT, RESULTS, SEEDS, UNITS
from training import unit_name


def _value(units, algorithm, arm, held, seed):
    name = unit_name(algorithm, arm, held, seed)
    path = units / f"{name}.json"
    if not path.exists():
        raise FileNotFoundError(f"unit result missing: {name}")
    return guard.read_json(path)["balanced_accuracy"]


def write_results(units, folder, algorithm="logistic"):
    foreign = {p.name for p in folder.glob("*.json")} - {f"{arm}.json" for arm in ARMS}
    if foreign:
        raise ValueError(f"other files in the results folder: {', '.join(sorted(foreign))}")
    tables = {arm: {held: {"balanced_accuracy": [_value(units, algorithm, arm, held, s) for s in SEEDS]} for held in HELD_OUT} for arm in ARMS}
    for arm, runs in tables.items():
        guard.write_json(folder / f"{arm}.json", {"method": arm, "runs": runs})


if __name__ == "__main__":
    write_results(UNITS, RESULTS, *sys.argv[1:])
