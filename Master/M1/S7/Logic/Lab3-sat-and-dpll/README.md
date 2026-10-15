# Lab3: SAT and DPLL

Lecture 3's reasoning algorithms, built and measured: a DPLL satisfiability solver written from scratch and checked against Z3, a sweep of random 3-SAT formulas that locates where they turn unsatisfiable and where they are hardest, graph colouring turned into clauses, forward chaining over a rule base with an agenda and premise counters, and, as a bonus, both solvers timed on pigeonhole formulas.

## State

Done: the four tasks and the bonus, as the staff's notebook completed and executed in the `m1ai-logic` env, and an explained Quarto book of five chapters. DPLL and Z3 agree on all 520 random formulas of the sweep (n = 60, 40 per ratio) and none of the 244 models DPLL returns fails the model check. The satisfiable share crosses one half near r = 4.42 (the lecture's large-n value is 4.27); DPLL is slowest on a plateau from r = 4.25 to 5.25, 45 to 57 times slower than at r = 3, while Z3's measured time is over 90% solver construction through the Python API. The 5-cycle is not 2-colourable and is 3-colourable, so its chromatic number is 3. Without the fact B, forward chaining fires no rule and Q is not entailed. On PHP(n+1, n), Z3 overtakes DPLL after n = 6 and is 4.3 times faster at n = 8.

The first DPLL typed into the notebook had two bugs, both described in chapter 1 of the book: it crashed when pure literals emptied the formula, and its two branches shared one assignment dict.

## Layout

- `solution/` holds the hand-in `logic-m1-ai-tutorial3.ipynb`: the staff's notebook under its own name, every blank filled, every question answered in a short **Answer.** cell, executed. Its code cells carry tags the book uses to show them.
- `solution-explained/` holds the Quarto book: five chapters following the four tasks and the bonus, `handin_cells.py` (runs a tagged cell of the hand-in, or reads what it printed), and `recap.json`.

## What the handout provides

The subject as a notebook to complete, `logic-m1-ai-tutorial3.ipynb`, with its given helpers (`simplify`, `pure_literals`, a random 3-SAT generator, a Z3 oracle); a one-page setup guide as PDF with its text extraction; and the staff's `requirements.txt`, `setup.sh` and `setup.ps1`, which build a `.venv`. That `.venv` is not used here: the course's conda env `m1ai-logic` (`../environment.yml`) holds the same packages.

## Running it

```bash
conda activate m1ai-logic
cd solution && jupyter nbconvert --to notebook --execute --inplace logic-m1-ai-tutorial3.ipynb && cd ..   # the hand-in, about a minute
cd solution-explained && quarto render                                                                  # the book, in _book/
```

Timings change from run to run; the numbers above and in the book are those of the run stored in the notebook.

## Where the explanation lives

This folder holds code. The concepts it uses are in the Notes vault, under
`S7/Logic/Labs/Lab 3 - SAT and DPLL.md` for the lab, and the concept notes
`DPLL Algorithm`, `Random 3-SAT Phase Transition` and `Conflict-Driven Clause Learning`.

## Source material

The subject notebook, the setup guide, `requirements.txt` and the two setup
scripts are the course staff's and are not redistributed here: see
[NOTICE](../../../../../NOTICE). They stay on disk in `handout/`, and
`.publishignore` keeps them out of this copy.
