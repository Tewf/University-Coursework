# Project logbook — LaTeX source

The *cahier de bord* for the TSP solver: what was decided, when, on what
evidence, and what it cost. It tracks the **thinking process and the evolution
of the project**, not the state of the finished code — what the code does at
any moment is readable from the code, and is not repeated here.

## The git history is the record; this gathers it

Commits are the fine-grained log. One commit is one subject, its subject line
says what changed and its body says **why**, since the diff already shows the
what. Each entry below names the commits it produced, so document and history
can be checked against each other. Anything with no commit behind it did not
happen, and where the two disagree the history wins.

This document adds only what a commit message has no room for: the
measurements behind a choice, and the questions that were still open when it
was made.

## Building it

```bash
make          # -> main.pdf
make clean
```

`latexmk` and `pdflatex` come from the TinyTeX install; beyond a base TeX
Live, the packages used are `algorithm2e`, `import`, `pgfplots`, `tcolorbox`
and `listings`.

## Layout

`main.tex` holds no prose: it sets the title and pulls in one folder per entry
with `\subimport`, in the order the work happened. New entries are appended,
never inserted, so the numbering stays a chronology. An entry folder holds its
`section.tex` and only the figures that entry cites. Shared setup — packages,
colours, the two callout boxes, notation — lives once in `preamble.tex`.

```
main.tex  preamble.tex  references.bib  Makefile
sections/01-method/       how the project is run and recorded; declared AI use
         02-setup/        the opening plan: a shared repository, and where AI helps
         03-instances/    what the fifteen files contain; one representation for all
         04-distances/    the weight function the subject leaves unspecified (issue #1)
         05-algorithms/   trivial, Held-Karp, and the third method   [open]
         06-evaluation/   protocol, and the published optima as oracle [open]
         07-conclusion/   where it stands                             [open]
```

## Two conventions inside the entries

Entries carry a date and the commits they produced. Beyond that there are two
callouts, and no other emphasis:

- **decision** (green) — a choice made and acted on, that a later entry can
  point back to.
- **open question** (red) — raised and not yet answered, kept visible so it
  cannot quietly disappear. Four are open right now; §7 lists them.

## Declared use of AI

Declared on the [DALIA scale](https://daliascale.org/) v1.0, per component,
as the specification allows:

| Component | Level | |
|---|---|---|
| `solution/` — the solver | **D1** tool-assisted | written by hand; AI read it back and reported defects without rewriting |
| `report/` — this logbook | **D4** AI-directed | the decisions are the author's, the prose was generated from them |

**D2** is the ceiling for the graded work — the solver, its tests, and the
choice and implementation of the algorithms. The solver sits at D1, inside it.

The logbook is a **declared exception**, kept at D4 rather than rewritten down
to D2. It is a record *about* the work, not the deliverable: what matters is
whether its chronology, decisions and measurements are true, which does not
depend on who phrased them. The scale allows components of one work to carry
different badges, and `sections/01-method/` states the carve-out and its
reasoning.

## Where the numbers come from

Every measurement quoted in §4 is reproducible from
[`../solution/`](../solution/) and the instances in
`../solution/TSP-instances/`. The optima the evaluation compares against are
the published TSPLIB optimal tours, which are cited and not claimed.
