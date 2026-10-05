# Lab3: SAT and DPLL

The lecture's algorithms, built and measured: a DPLL solver checked against Z3,
the random 3-SAT phase transition plotted, graph colouring encoded in CNF, and
forward chaining instrumented so its derivation order can be read.

## State

Done: all four tasks and the bonus, in
[Lab3-sat-and-dpll.ipynb](solution/Lab3-sat-and-dpll.ipynb), run top to bottom in the
`m1ai-logic` conda env (its kernel of the same name) rather than the staff's
`.venv`. The DPLL first typed into the handout is kept there, corrected in the
lab-root copy: it crashed once pure literals emptied the formula, and its two
branches shared one assignment dict. DPLL and Z3 agree on all 520 random
formulas of the sweep, and every model DPLL returns is checked clause by clause.

## What it asks

| Task | Budget | What it wants |
|---|---|---|
| 1 — DPLL | ≈40 min | `dpll(clauses, assignment)`: unit-propagate to a fixpoint, detect the empty clause, branch on a literal and recurse on `lit` then `-lit`, each branch on its own copy of the assignment. Pure-literal elimination is a bonus. Then a `check` that the returned model really satisfies the formula |
| 2 — Phase transition | ≈25 min | Random 3-SAT over a range of ratios `r = m/n`: satisfiable fraction, DPLL runtime, Z3 runtime, all three plotted. Locate the 50% crossing and each solver's peak, and say whether the hard region sits on the transition |
| 3 — Graph colouring | ≈20 min | Encode $k$-colourability with $X_{v,c}$ under `var(v,c) = (v-1)*k + c`: at least one colour, at most one colour, and no edge monochromatic. Count the variables and the clauses each constraint contributes, decode an assignment back to a colouring, and run $C_5$ at $k=2$ and $k=3$ |
| 4 — Forward chaining | ≈15 min | Agenda-based forward chaining on a definite KB, indexed atom-to-rule rather than rescanning every rule, reporting entailment, derivation order and rule-firing count. Then re-run without the fact `B` and explain the result by least-model semantics |
| Bonus | — | Encode the pigeonhole formula PHP(n+1, n) and plot DPLL against Z3 for n = 3..6 |

Formulas are DIMACS-style throughout: a literal is a signed integer, a clause a
list of them, a formula a list of clauses, an assignment a dict of the variables
decided so far. `simplify` and the Z3 oracle are given and used as they are.

## Running it

The staff ship their own environment, a `.venv` rather than a conda env:

```bash
bash handout/setup.sh        # .venv + z3-solver, matplotlib, jupyter, ipykernel
source .venv/bin/activate
```

In VS Code, select the `.venv` interpreter and the `Python (S3 SAT)` kernel.

Then copy the subject out of `handout/` and open the copy — the copy is what
gets committed, `handout/` never changes:

```bash
cp handout/logic-m1-ai-tutorial3.ipynb Lab3-sat-and-dpll.ipynb
jupyter lab Lab3-sat-and-dpll.ipynb
```

## Where the explanation lives

This folder holds code. The concepts it needs — the Horn fragment, forward
chaining and its least model, DPLL's three moves, why CDCL beats plain DPLL on
the pigeonhole family, and where the phase transition comes from — are notes in
the Notes vault, one per concept.

## Source material

The subject notebook, the setup guide, `requirements.txt` and the two setup
scripts are the course staff's and are not redistributed here: see
[NOTICE](../../../../../NOTICE). They stay on disk in `handout/`, and
`.publishignore` keeps them out of this copy.
