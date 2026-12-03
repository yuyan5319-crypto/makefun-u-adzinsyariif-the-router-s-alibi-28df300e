# Router alibi, take three.
#
# One joke, told by a household router, for the make.fun bounty of the
# same name. This script checks the joke fits the 140-character ceiling,
# then drops it into the grading slot where the judge picks it up.

from pathlib import Path

CEILING = 140
GRADING_SLOT = Path("/output") / "entry.txt"

EXCUSE = "I cut the call mid-proposal — the ring came from a pop-up ad, and somebody had to save you from yourself."


def _fits(joke):
    return 0 < len(joke) <= CEILING


def _hand_over(joke):
    GRADING_SLOT.parent.mkdir(parents=True, exist_ok=True)
    GRADING_SLOT.write_text(joke, encoding="utf-8")


def run():
    joke = EXCUSE.strip()
    if not _fits(joke):
        raise SystemExit(f"joke runs {len(joke)} characters; ceiling is {CEILING}")
    _hand_over(joke)
    print(f"delivered ({len(joke)} characters): {joke}")


run()
