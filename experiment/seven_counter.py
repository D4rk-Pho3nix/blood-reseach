import guard
import late_counter
import loader
import rebuilt
import seven_cancers
from settings import PAPER, SECONDARY

NAME = "rebuilt model for seven cancer types"


def main():
    loader.require_lock("seven_counter", PAPER)
    s = seven_cancers.samples()
    model = seven_cancers.fit(s, seven_cancers.drawn(s, 0))
    score = lambda data: seven_cancers.scores_of(data, model)
    named = lambda data: {NAME: score(data)}
    guard.write_json(SECONDARY / "seven-counter.json", {"surgery": late_counter.around_surgery(named), "liver disease": late_counter.liver(named), "value distribution": rebuilt.value_distribution({NAME: score})})


if __name__ == "__main__":
    main()
