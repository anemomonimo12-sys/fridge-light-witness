"""Fridge Light Witness: one line from the fridge light at 3 a.m.

Writes the entry line to /output/entry.txt. Deterministic, no
network, no randomness, no external dependencies.
"""

import os

LINE = (
    "3 a.m., fork-deep in Dad's cold meatloaf, mumbling 'just trimming "
    "the dry end': you'll blame Biscuit the cat at breakfast, and I "
    "never testify\u2014I only shine."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
