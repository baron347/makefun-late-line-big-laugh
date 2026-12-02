#!/usr/bin/env python3
"""Late Line, Big Laugh — one funny excuse for being late to work.

Writes a single line of text (1-140 chars, UTF-8) to /output/entry.txt.
Deterministic: the same bytes on every run.
"""

import os

ENTRY = "A goose formed a one-bird picket line across my driveway, and I respect the strike."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
