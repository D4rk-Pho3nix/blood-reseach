import json

from settings import SECONDARY


def test_groups_match_the_other_late_models():
    new, late = (json.loads((SECONDARY / f"{n}.json").read_text()) for n in ("seven-counter", "late-counter"))
    for part in ("surgery", "liver disease"):
        (mine,), other = new[part].values(), late[part]["rebuilt four-microRNA model"]
        assert {k: r["total"] for k, r in mine.items()} == {k: r["total"] for k, r in other.items()}
