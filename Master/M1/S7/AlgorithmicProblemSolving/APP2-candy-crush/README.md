# APP2: Splitting a candy stick for maximum sellable length

A stick of two kinds of unit segments, cut into pieces to sell as much length
as possible, worked through a greedy attempt, brute force, then dynamic
programming.

## State

Written: [report/](solution/report), six pages, one LaTeX folder per section —
the problem and its prefix-balance walk, the dynamic program on prefixes with
its Bellman equation and proof, the plain recursion that explodes into exactly
2^N calls and memoization, the greedy first attempt and a proof that it sells at
least half the optimum, a measured comparison, and the complexity proofs. Every
number in it comes from [implementation/](solution/implementation), which tests
each solver against an exhaustive search. A film in seven chapters, made for the
earlier five-method version of the report, is in [animation/](solution/animation).
[animation-iterative/](solution/animation-iterative) holds two films of the iterative
DP, one per report version (final and first), stepping through every inner-loop
step and RecoverCuts.

## Layout

Two folders hold the work:

- `solution/` holds the deliverable: `report/`, `animation/`, and `implementation/`, every solver with its tests and benchmark.
- `solution-explained/` holds the explained Quarto book, [`solution-explained/`](solution-explained/): one section per approach, what was asked, what was done and why, each solver shown from `implementation/candy_stick.py` and run on the subject's two reference sticks and on the counter-examples, then the tests and the report's tables.

## What the handout provides

Nothing beyond the subject itself: no starter code or data ships with this
practical.

## Running it

The report builds with `cd solution/report && make`. The numbers come from
`cd solution/implementation && python tests.py && python benchmark.py`
(Python ≥ 3.10, standard library only; under half a minute for the benchmark).
The book imports the same module: render it with `quarto render` from `solution-explained/`; its cells run on the kernel "Python (m1ai-programming)", and its output `_book/` is committed and served by the site.

## Where the explanation lives

Not here. The concept note for it is in the Notes vault, under
`S7/Algorithmic Problem Solving/Projects/APP2 - Candy Crush.md`.

## Source material

The subject is by Nguyen Kim Thang, Enikő Kevi and Lorena León (UGA), licensed
CC BY-SA 3.0, and is **not redistributed here**: see
[NOTICE](../../../../../NOTICE). It sits in `handout/`, the PDF beside the
`.txt` extraction that makes it greppable, and `.publishignore` keeps that
directory out of this copy.
