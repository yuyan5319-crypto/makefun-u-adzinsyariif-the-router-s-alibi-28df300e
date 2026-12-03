#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty entry.

Writes one original comedic one-liner, spoken in the voice of a WiFi
router explaining why it dropped the connection at the worst possible
moment, to /output/entry.txt (the file the grader reads and judges).
"""

import os

ONE_LINER = (
    "I heard your interviewer ask about your biggest weakness, "
    "so I dropped the call to help \u2014 you're welcome. "
    "Spoiler: it's me."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    line = ONE_LINER.strip()
    assert 1 <= len(line) <= 140, f"line is {len(line)} chars, must be 1-140"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    print(line)


if __name__ == "__main__":
    main()
