# APP4: Approximating the shortest drilling tour

A drill that must visit every hole on a circuit board once, ordered to beat a
naive baseline and guaranteed, via a spanning-tree argument, to never cost
more than twice the shortest possible tour.

## State

Written: [report/](solution/report), eight pages, one LaTeX folder per section —
the drilling order as a closed tour in the plane and why trying every order is
out, the order in use shown to have no constant factor on a two-column family,
the nearest-hole rule shown not optimal on a doubling column, Prim's algorithm
with the cut property that makes its tree minimum, the double-tree order with
the two-lemma proof that it is a 2-approximation, Christofides' matching for a
factor 3/2 in outline, and the four orders measured. Every number in it comes
from [implementation/](solution/implementation), which checks each claim on
random boards, against the tree bound at a hundred holes and against an exact
Held-Karp tour at ten.

## Layout

- `solution/` holds the deliverable: `report/`, and `implementation/`, every order with its tests and benchmark.

## What the handout provides

Nothing beyond the subject itself: no starter code or data ships with this
practical.

## Running it

The report builds with `cd solution/report && make`. The numbers come from
`cd solution/implementation && python tests.py && python benchmark.py`
(Python ≥ 3.10, standard library except `networkx` for Christofides' matching,
in the `m1ai` environment; a few seconds in all).

## Where the explanation lives

Not here. The concept note for it is in the Notes vault, under
`S7/Algorithmic Problem Solving/Projects/APP4 - Hole Drilling.md`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA), licensed
CC BY-SA 3.0, and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, the PDF beside the
`.txt` extraction that makes it greppable, and `.publishignore` keeps that
directory out of this copy.
