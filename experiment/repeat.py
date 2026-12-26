from threadpoolctl import threadpool_limits

import guard
import metrics
import training
from settings import ARMS, HELD_OUT, PRIMARY_THREADS, SEEDS, UNITS

if __name__ == "__main__":
    names = [training.unit_name("logistic", a, h, s) for a in ARMS for h in HELD_OUT for s in SEEDS]
    stored = {n: guard.read_json(UNITS / f"{n}.json") for n in names}
    complete = all(r[m] is not None or r[f"{m}_reason"] for r in stored.values() for m in metrics.NAMES)
    nulls = sum(r[m] is None for r in stored.values() for m in metrics.NAMES)
    print("units", len(stored), "all seven measures or a reason", complete, "nulls", nulls)
    x, groups, slides, _, _ = training.eligible()
    for arm, share in ARMS.items():
        with threadpool_limits(PRIMARY_THREADS):
            again, _ = training.run_split(x, groups, slides, share, "breast_ovary", 7, training.fit_primary)
        old = stored[training.unit_name("logistic", arm, "breast_ovary", 7)]
        gap = max(abs(again[m] - old[m]) for m in metrics.NAMES if old[m] is not None)
        print(arm, "largest gap on repeat", gap, "ok" if gap <= 1e-6 else "DIFFERS")
