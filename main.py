#!/usr/bin/env python3
"""Write one line from a time traveler's journal after a visit to today.

Deterministic: no clock, no randomness, no network. Writes exactly one
line (no trailing newline) to /output/entry.txt.
"""

import os

ENTRY = (
    "Day 214: the carriage stared at glowing glass in their palms, "
    "laughing at strangers' jokes, while a red sunset slipped by the "
    "windows and nobody looked up."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
