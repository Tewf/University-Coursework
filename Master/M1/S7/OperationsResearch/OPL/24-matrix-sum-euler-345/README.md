# Project Euler 345, matrix sum

Model Project Euler's problem 345 (the maximum matrix sum) as a mathematical program, with the matrix loaded from `data1.dat`.

The statement itself is just a link to projecteuler.net/problem=345 and an image (`assets/euler345.jpg`) that was not included in the download.

## State

Answered in `euler.mod` as an assignment problem. Optimum 13 938 on `data1.dat`, matched by a dynamic programme over sets of used columns.

The `.mod` was not run on CPLEX: its optimum comes from its PuLP twin, `check_euler.py`, as the [course README](../../README.md#running-an-exercise) explains.

## What is provided

- `handout/24-matrix-sum-euler-345.md` — the Caseine statement, as given
- `euler.mod` — OPL template, completed here
- `data1.dat` — the matrix for the instance
- `configExe` — the Caseine grader config, names `euler.mod` and `data1.dat`

## Running it

A Caseine VPL exercise, graded on Caseine's CPLEX: how to run it locally is in the [course README](../../README.md#running-an-exercise).

## Where the explanation lives

Not here: see the [course README](../../README.md#where-the-explanations-live).

## Source material

Not redistributed here: see the [course README](../../README.md#source-material) and [NOTICE](../../../../../../NOTICE).
