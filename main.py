#!/usr/bin/env python3
"""Standup Alibi Sprint entry.

Writes a single-sentence excuse for missing the morning standup to
/output/entry.txt. Deterministic, self-contained, no network, no files.
"""

import os

ENTRY = (
    "Sorry I missed standup — my parrot learned to say 'standup is cancelled' "
    "in my manager's voice and I believed him for two hours."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
