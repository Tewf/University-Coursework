# APP3: Minimum-room school scheduling

A day of courses with start and end times, per-course headcounts, room
capacity and pairwise cleanup delays, reduced to the fewest interchangeable
rooms that can run them all.

## State

Written: [report/](solution/report), one LaTeX source for two reports by the
group's five members: `main.pdf`, the problem as a maximum flow and the
minimum cut that proves the answer, and `main-lp.pdf`, the same with the
problem as a linear program whose dual is that cut. Its README says what each
holds. [implementation/](solution/implementation) checks the three answers
against an exhaustive search on tiny days.

## Layout

- `solution/` holds the deliverable: `report/`, and `implementation/`, the solvers with their tests and benchmark.

## What the handout provides

Nothing beyond the subject itself: no starter code or data ships with this
practical.

## Running it

The report builds with `cd solution/report && make`. The numbers come from
`cd solution/implementation && python tests.py && python benchmark.py`
(Python ≥ 3.10, standard library only; about half a minute for the benchmark).

## Where the explanation lives

Not here. The concept note for it is in the Notes vault, under
`S7/Algorithmic Problem Solving/Projects/APP3 - Scheduling.md`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA), licensed
CC BY-SA 3.0, and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). Kept on the private side; see the [course README](../README.md#source-material).
