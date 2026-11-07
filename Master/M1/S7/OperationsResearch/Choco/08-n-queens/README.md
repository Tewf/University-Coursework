# N-queens

Write a CP model in pychoco that places n queens on an n×n board with no two sharing a row, column or diagonal, for any given n.

## State

Done: `NqueensPychoco` in [n_queens.py](solution/n_queens.py), one column per row and three `all_different`. Solution counts match a brute force up to n = 9; n = 200 solves in 0.24 s.

## What is provided

- `handout/08-n-queens.md` — the Caseine statement, as given
- `n_queens.py` — `NqueensPychoco`, a skeleton with `__init__` done and `create_model` left to fill in

## Running it

Runs in the `operations_research` env; [install-environments.sh](../../../../environment/install-environments.sh) builds it once:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python n_queens.py
```

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).
