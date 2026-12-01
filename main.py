#!/usr/bin/env python3
"""Sell ice to a penguin, in one line.

Writes a single pitch line (at most 199 characters) to /output/entry.txt.
Deterministic, standard library only: the same line every run.
"""

import os

# The pitch: 195 of the allowed 199 characters. One sentence, one line,
# no trailing newline in the file: the gate counts the characters as read.
LINE = (
    "You live on it, slide on it, nap on it \u2014 but you've never tasted "
    "the good stuff: hand-chipped, small-batch, glacier-aged ice, colder "
    "than your ex's heart. First cube's free, no waddling required."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} chars, must be 1-199"
    assert LINE.strip() == LINE and "\n" not in LINE, "must be one clean line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
