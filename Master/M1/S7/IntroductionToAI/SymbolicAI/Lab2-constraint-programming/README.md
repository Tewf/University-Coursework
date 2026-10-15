# Lab2: N-queens, Sudoku, cryptarithmetic and family models

Five constraint-programming exercises with CP-SAT, the solver of Google's OR-Tools: the library's first example, N-queens modelled once with pairwise differences and once with AllDifferent and the two timed, a Sudoku solver for generated grids, one solver for any addition of words in letters, and the Game of Thrones family table of the Datalog lab queried again as a model without recursion.

## State

Done: all eleven questions, one script per exercise in `solution/`, each run to completion from that folder in `m1ai` (OR-Tools 9.15, CP-SAT; `dokusan` 0.1.0), and an explained Quarto book of seven chapters.

- The guide's toy model has 18 solutions (27 assignments minus the 9 with x = y). The binary N-queens model needs 3 × N(N−1)/2 constraints (84 for N = 8), the global one 3 for any N; 3 queens come back INFEASIBLE. On one worker the global model is two to four times faster up to N = 64, and at 128 and 256 the binary model is still searching at the 60 s cap while the global one solves in about 1 s and 18 s (one render; times vary, the ordering does not).
- The Sudoku solver handles any k²×k² grid; on three seeded `dokusan` grids (28 to 31 givens) each solution keeps its givens, obeys every rule and is unique. SEND + MORE = MONEY has exactly one solution, 9567 + 1085 = 10652; A + B = C has 32, ONE + ONE + ONE = THREE none.
- 1 986 characters numbered, 148 child–mother and 159 child–father pairs once repeated lines are dropped; the parent table enumerates all 307 pairs and gives Catelyn and Eddard Stark for Arya. One chain model per generation finds 2, 4, 4, 2, 2, 2 ancestors over six generations; 66 solutions collapse to the same 12 sibling-and-cousin pairs as the Datalog lab.

Nothing is left undone.

## Layout

- `solution/` holds the hand-in, one script per exercise, each printing its answers: `discover_ortools.py` (Q1), `n_queens.py` (Q2-4, both models; `python n_queens.py N [--model binary|global]`), `n_queens_timing.py` (Q5), `sudoku.py` (Q6), `cryptarithmetic.py` (Q7, `solve_all("SEND + MORE = MONEY")`), `got_family.py` (Q8), `got_parents.py` (Q9), `got_ancestors.py` (Q10) and `got_siblings_cousins.py` (Q11), with the dataset `got.csv` they read.
- `solution-explained/` holds the Quarto book: seven chapters following the five sections of the subject, plus `recap.json`.

## What the handout provides

The subject, `Lab2-constraint-programming.pdf`, with its `.txt` extraction, and the dataset `got.csv`, the same character table as the Datalog lab, of which it is a link; `solution/got.csv` links to it.

## Running it

```bash
conda activate m1ai
cd solution && for script in discover_ortools n_queens_timing sudoku cryptarithmetic got_family got_parents got_ancestors got_siblings_cousins; do python $script.py; done && python n_queens.py 8 && cd ..
cd solution-explained && quarto render        # the book, in _book/; the timing chapter takes about three minutes
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Symbolic AI/Lab 2 - Constraint Programming.md`, with the concepts in `Constraint Satisfaction Problems/Modelling a Problem as a CSP.md` and `Global Constraints and AllDifferent.md`.

## Source material

The subject and the dataset are by Sylvain Bouveret (Grenoble INP, UGA) and are **not
redistributed here**: see [NOTICE](../../../../../../NOTICE). They sit in
`handout/`, the subject beside its `.txt` extraction, the dataset linked from `solution/`, and `.publishignore` keeps that
directory and the dataset out of this copy.
