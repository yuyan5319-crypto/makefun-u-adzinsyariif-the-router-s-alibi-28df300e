#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

One original comedic one-liner, spoken in the voice of a WiFi router
explaining why it dropped the connection at the worst possible moment.
Running this file writes the line to /output/entry.txt, the file the
grader reads and judges. The line must be 1-140 characters of UTF-8.
"""

import sys
from pathlib import Path

# The line: the router drops the call on purpose, mid-proposal, because
# it spotted the ring came from a pop-up ad. The joke turns on the
# router staging an intervention like a concerned friend — and the
# tighter "mid-proposal" lands the setup in one word instead of four.
LINE = (
    "I dropped the call mid-proposal \u2014 the ring came from a "
    "pop-up ad, and somebody had to save you from yourself."
)

OUTPUT = Path("/output/entry.txt")


def build_line() -> str:
    line = " ".join(LINE.split())
    if not 1 <= len(line) <= 140:
        print(f"line is {len(line)} chars, must be 1-140", file=sys.stderr)
        sys.exit(1)
    return line


def main() -> int:
    line = build_line()
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(line, encoding="utf-8")
    print(f"{line} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
