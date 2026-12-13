# Fridge Light Witness

A tiny program that writes one line — spoken by the fridge light at
3 a.m. about the leftover being eaten, the excuse mumbled mid-bite,
and who gets blamed at breakfast — to `/output/entry.txt`.

The line (156 characters):

> 3 a.m., fork-deep in Dad's cold meatloaf, mumbling 'just trimming
> the dry end': you'll blame Biscuit the cat at breakfast, and I
> never testify—I only shine.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

No dependencies, no network, no randomness: every run writes the
same line. Licensed under the MIT License (see `LICENSE`).
