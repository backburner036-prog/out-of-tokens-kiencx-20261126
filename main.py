#!/usr/bin/env python3
"""Out of Tokens, Mid-Sentence — make.fun entry.

Writes one funny one-line error message — the line an AI agent shows
when it runs out of tokens mid-sentence — to /output/entry.txt.
The line is written exactly once, with no trailing newline, so the
file holds a single 99-character line of UTF-8 text.
"""

import os

ENTRY = (
    "Error: this sentence ran out of tokens. "
    "Please insert coin to continue, or lower your expectations."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # Output contract: exactly one line, 1-140 UTF-8 chars, no trailing
    # newline — the judge reads /output/entry.txt as a single line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
