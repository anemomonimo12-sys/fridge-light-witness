"""Fridge Light Witness, revised: the light tells it plainer this time.

One line, spoken by the fridge light at 3 a.m.: the leftover, the
excuse mumbled over it, and who takes the blame at breakfast.
Deterministic, no network, no randomness, no dependencies.
"""

import os

# Beat by beat: cold lasagna eaten by hand, the "saving it from
# drying out" excuse, the dog framed at breakfast — and the turn:
# the light is not a witness for the defence, it is the accomplice
# that keeps the secret because it gets switched off with the door.
LINE = (
    "3 a.m., cold lasagna by hand, whispering 'it dries out by "
    "morning': the dog takes the blame at breakfast — I keep "
    "secrets, I go dark with the door."
)

MAX_CHARS = 160


def write_entry(path: str = "/output/entry.txt") -> str:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    return LINE


if __name__ == "__main__":
    write_entry()
