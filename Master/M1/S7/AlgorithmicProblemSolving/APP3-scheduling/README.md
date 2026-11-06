# APP3: Minimum-room school scheduling

A day of courses with start and end times, per-course headcounts, room
capacity and pairwise cleanup delays, reduced to the fewest interchangeable
rooms that can run them all.

## State

Written: [report/](solution/report), five pages under the course's five headings, one LaTeX folder per section —
the compatibility rule and why it draws a directed acyclic graph, the reduction
to a minimum path cover and then to a maximum flow with its two-way proof, why
capacities replace one node per room-slot, the first-fit heuristic as an
approximation algorithm with its peak lower bound, its exactness without
preparation times, its $(T+\mathrm{OPT})/2$ bound and the family on which its
ratio grows with $N$, a measured comparison, and the complexities. Every number
in it comes from [implementation/](solution/implementation), which holds the
exact answer to the three samples against an exhaustive search on tiny days.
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
[NOTICE](../../../../../NOTICE). It sits in `handout/`, the PDF beside the
`.txt` extraction that makes it greppable, and `.publishignore` keeps that
directory out of this copy.
