# Magic square

Write a CP model in pychoco that finds an order-n magic square in standard form — every row, column and both diagonals summing to the same value, with the smallest corner cell first and the second cell smaller than its mirror.

## State

Done. The model finds the single standard-form square of order 3 and enumerates 880 of order 4; each was rechecked outside the model.

## What is provided

- `handout/02-magic-square.md` — the original Caseine statement, wording untouched
- `magic_square.py` — `MagicSquarePychoco`, every method a `#TODO` stub

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python magic_square.py
```

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).
