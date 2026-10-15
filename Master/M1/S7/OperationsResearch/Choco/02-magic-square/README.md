# Magic square

Write a CP model in pychoco that finds an order-n magic square in standard form — every row, column and both diagonals summing to the same value, with the smallest corner cell first and the second cell smaller than its mirror.

## State

Done. The model finds the single standard-form square of order 3 and enumerates 880 of order 4; each was rechecked outside the model.

## What is provided

- `handout/02-magic-square.md` — the original Caseine statement, wording untouched
- `magic_square.py` — `MagicSquarePychoco`, every method a `#TODO` stub

## Running it

One conda environment for the whole subject, declared once in
[environment.yml](../../environment.yml):

```bash
conda env create -f ../../environment.yml
conda activate operations_research
```

Then:

```bash
cd solution && python magic_square.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
