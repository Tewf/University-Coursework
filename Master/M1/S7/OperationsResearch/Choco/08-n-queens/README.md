# N-queens

Write a CP model in pychoco that places n queens on an n×n board with no two sharing a row, column or diagonal, for any given n.

## State

Done: `NqueensPychoco` in [n_queens.py](solution/n_queens.py), one column per row and three `all_different`. Solution counts match a brute force up to n = 9; n = 200 solves in 0.24 s.

## What is provided

- `handout/08-n-queens.md` — the original Caseine statement, wording untouched
- `n_queens.py` — `NqueensPychoco`, a skeleton with `__init__` done and `create_model` left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python n_queens.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
