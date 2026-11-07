# Worked example from the short OPL tutorial

Save, run and evaluate the example model exactly as given, to confirm the Caseine VPL workflow works end to end, without changing anything in it.

## State

Done as far as this machine allows: `example.mod` is unchanged, as the exercise wants, and `check_example.py` solves the same model in PuLP with HiGHS: optimum 114 at x = 23, y = -32, w = -42, every constraint rechecked from the values. The `.mod` itself was not run here (no CPLEX); Save, Run and Evaluate remain to be done on Caseine.

## What is provided

- `handout/01-opl-example.md` — the original Caseine statement, wording untouched
- `example.mod` — the tutorial's own worked example: a complete three-variable model, ready to run
- `configExe` — the Caseine grader config, names `example.mod`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).
