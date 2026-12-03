#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

Writes the single text a houseplant sends its owner after a week
without water to /output/entry.txt.

Deterministic: the same line, byte for byte, on every run.
Standard library only; no network, no input files.
"""

import os

ENTRY = "Day seven. The soil cracked, the leaves curled, and you still think I'm decorative."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
