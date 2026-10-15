# Warehouse location problem

Write a CP model in pychoco for the CSPLib warehouse-location problem: which candidate warehouses to open and which store connects to which, each warehouse capped in how many stores it serves, to minimise total fixed and connection cost.

## State

Done: `WarehouseLocation` in [warehouse_location.py](solution/warehouse_location.py). On the provided data the optimum is 383, proven by the solver and recomputed by an independent dynamic program.

## What is provided

- `handout/09-warehouse-location.md` — the original Caseine statement, wording untouched
- `warehouse_location.py` — `WarehouseLocation`, a documented skeleton, body left to fill in

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python warehouse_location.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (course staff) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
