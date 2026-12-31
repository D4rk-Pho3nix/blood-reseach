import json

import draws
from settings import SECONDARY


def test_spread():
    assert draws.spread([3, 1, 2]) == {"lowest": 1, "median": 2.0, "highest": 3}


def test_the_first_seed_gives_the_stored_counts():
    first = json.loads((SECONDARY / "draws.json").read_text())["by seed"][0]
    stored = json.loads((SECONDARY / "rebuilt-by-route.json").read_text())
    assert first["cancers, GSE211692"] == stored["GSE211692, without GSE137140"]["all but breast cancer"]["called_cancer"]
    assert first["benign patients"] == stored["GSE211692"]["benign patients"]["called_cancer"]
