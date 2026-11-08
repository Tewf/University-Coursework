# APP3: Minimum-room school scheduling

A day of courses with start and end times, per-course headcounts, room
capacity and pairwise cleanup delays, reduced to the fewest interchangeable
rooms that can run them all.

## State

Written: [report/](solution/report), four pages, one LaTeX folder per section:
the compatibility rule, the problem modelled as a maximum flow that counts
reused rooms, Edmonds-Karp, and the minimum cut that proves the answer, drawn
and stepped in the residual graph on Instance 2.
[implementation/](solution/implementation) checks the three answers against an
exhaustive search on tiny days.
[report-lp/](solution/report-lp) is the same report with one more section,
the problem as a linear program, whose dual is the minimum cut.
The report is signed by the group's five members.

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
