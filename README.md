# Project: TSP solver

The Travelling Salesman Problem, solved exactly and then approximately, and the
two measured against each other.

## State

In progress. The reader that turns any supported instance into one
lower-triangular distance matrix is being written and does not compile yet;
no solver exists. How the distances are defined is
[issue #1](https://github.com/Tewf/TSP/issues/1), still open.

## What the handout provides

Unpacked in place, so this folder reads as a working project rather than an
archive beside a drop zone. Neither is redistributed here — see Source
material below.

- `instance_generator.py`
- `TSP-instances.zip`, unpacked into `solution/TSP-instances/coord/` and
  `solution/TSP-instances/lower_diag/`, where the build and the tests reach
  them by a path that does not climb out of the project

## Running it

Not yet runnable: the build script is not written and no program has a
`main`. Once it is, a single `bash build-TSPsolver.sh` at the project root is
meant to produce `build/TSPsolver` — taking an instance path, an output path,
and an optional method flag — and `build/tests`.

Meanwhile the library alone builds from [`solution/`](solution/):

```bash
cd solution && cmake --preset debug && cmake --build --preset debug
```

## The record of how it was built

Decisions, dated, with what was measured and what is still open:
[`report/`](report/) — `make` there builds `main.pdf`. The commits carry the
same reasoning one change at a time.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/Project - TSP Solver/Project - TSP Solver.md`.

## Done with a partner

Done with a partner; the folder is also a repository of its own, shared with them.

## Source material

The subject and `instance_generator.py` are by E. Foussard (UGA) and are **not
redistributed here**: see [NOTICE](../../../../../NOTICE). It sits in
`handout/`, the PDF beside the `.txt` extraction that makes it greppable, and
`.publishignore` keeps that whole directory, `instance_generator.py`, and
`TSP-instances/` out of this copy. The TSPLIB instances themselves belong
to their original authors and are cited, not claimed.
