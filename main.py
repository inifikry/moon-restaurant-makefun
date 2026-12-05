#!/usr/bin/env python3
"""One-sentence Moon restaurant review.

Writes exactly one sentence reviewing the Moon as a restaurant,
as if the diner has just eaten there, to /output/entry.txt.
"""

import os

ENTRY = (
    "The crater-side dining room serves freeze-dried grey dust that the menu "
    "calls a tasting course, the waiter answers a light-second late, the bill "
    "costs more than the rocket, and still I would go back tomorrow, for the "
    "silence alone."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
