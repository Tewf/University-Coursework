# Heterosquare puzzle

Write a CP model in pychoco that finds order-3 heterosquares in standard form — every row, column and diagonal summing to a *different* value — and use it to check the claim that 3,120 essentially different ones exist.

## State

Done. The model counts 3120 standard-form heterosquares of order 3, which confirms the claimed figure (a scan of all 9! squares agrees), and none of order 2.

## What is provided

- `handout/06-heterosquare.md` — the original Caseine statement, wording untouched
- `heterosquare.py` — `HeteroSquarePychoco`, a skeleton with commented `#TODO` hints, body left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python heterosquare.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
