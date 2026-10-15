# Steel production, several instance sizes

Solve the steel-production instances Caseine provides, with the 'M2' CP model, over instances from 10 up to 111 orders, each run under a 5-second time limit.

The statement points at the course's CP exercise sheet for the problem description rather than restating it here.

## State

Done: model M2 in [steel_prod_solver_m2.py](solution/steel_prod_solver_m2.py), with first-fit-decreasing branching behind `withDedicatedSearch`. Loss 0 proven on steel10_7_3, A, B and C. On the 111-order instances the solutions are feasible but not proven optimal; with the default search two of them get no solution within 5 s or 60 s. `executable.py` reads Caseine's `lib/steel_production/` paths, which `solution/` keeps as Caseine laid them out.

## What is provided

- `handout/11-steel-production.md` — the original Caseine statement, wording untouched
- `steel_prod_solver_m2.py` — `SteelProdSlvM2`, the CP model class referred to as M2, with some methods left to fill in
- `steel_instance.py` — `SteelInstance`, reads orders, slabs and colours from a `.mill` file
- `executable.py` — solves a given instance file with a 5-second time limit
- `lib/steel_production/*.mill` — nine steel-production benchmark instances, 10 to 111 orders

## Running it

The subject runs in the `operations_research` env, which
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
../../../../environment/install-environments.sh operations_research   # once per machine
conda activate operations_research
```

Then:

```bash
cd solution && python executable.py
```

## Where the explanation lives

Not here: the concept notes for Operations Research live in the Notes vault, under `S7/Operations Research/`.

## Source material

The statement is a Caseine VPL exercise (Hadrien Cambazard) and is not redistributed here: see [NOTICE](../../../../../../NOTICE). It stays with the work on the private side, in `handout/`, and `.publishignore` keeps it out of this copy.
