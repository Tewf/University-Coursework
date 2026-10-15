# Find digits where ABCDE*4=EDCBA

Write a CP model in pychoco for the digit puzzle ABCDE×4=EDCBA: five different digits satisfying that scalar relation.

## State

Done. The model gives 21978 × 4 = 87912, the only solution, as a scan of all five-digit numbers confirms.

## What is provided

- `handout/03-abcde.md` — the original Caseine statement, wording untouched
- `abcde.py` — `ABCDE`, a documented skeleton with a scalar-constraint hint, body left to fill in

## Running it

One conda environment for the whole subject, declared once in
[environment.yml](../../environment.yml):

```bash
conda env create -f ../../environment.yml
conda activate operations_research
```

Then:

```bash
cd solution && python abcde.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
