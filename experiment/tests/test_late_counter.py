import json

from settings import SECONDARY

read = lambda name: json.loads((SECONDARY / f"{name}.json").read_text())


def test_groups_match_the_first_run():
    late, surgery, liver = read("late-counter"), read("surgery")["surgery"]["calls"]["miRBiT"], read("counter")["liver_disease"]["miRBiT"]
    for name in late["surgery"]:
        assert [late["surgery"][name][k]["total"] for k in ("before", "after")] == [surgery[k]["total"] for k in ("before", "after")]
        assert [late["liver disease"][name][k]["total"] for k in ("all", "hepatitis", "cirrhosis")] == [liver[k]["total"] for k in ("all", "hepatitis", "cirrhosis")]
