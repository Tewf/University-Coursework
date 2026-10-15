# Sujiko puzzle

Write a CP model in pychoco that places 1 to 9 once each on a 3×3 grid so the four overlapping 2×2 quadrants sum to given clue values.

## State

Done. The default puzzle's single solution is 1 4 9 / 3 2 6 / 8 5 7, confirmed by a scan of all 9! grids; `python sujiko.py` prints it.

## What is provided

- `handout/05-sujiko.md` — the original Caseine statement, wording untouched
- `sujiko.py` — `Sujiko`, a documented skeleton with default clues, body left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python sujiko.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
