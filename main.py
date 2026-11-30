#!/usr/bin/env python3
"""Write the funniest deadline excuse to /output/entry.txt.

The entry is a single line of at most 120 characters: the funniest excuse
a human gives for missing a deadline. The program writes that line exactly,
byte-identically on every run, with no trailing newline, and leaves the
file readable by every user (mode 0644) so the grader can collect it.
"""

import os

EXCUSE = "My toddler renamed the file 'poop' and I spent two hours searching for it."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE
    if not 1 <= len(text) <= 120:
        raise SystemExit("excuse must be 1 to 120 characters, got %d" % len(text))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
