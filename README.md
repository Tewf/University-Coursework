# Project: Alpes Advisor

The course's graded work, done in pairs: one knowledge base of Alpine
geography (peaks, the massifs and communes they sit in, the ski resorts)
reasoned over with four of the course's formalisms in turn. The data is
incomplete and holds deliberate anomalies, which the models must detect or
cope with rather than fix.

Due **22 November 2026, 23:59**. Graded by an individual quiz on the project's
own results (60 %, notebook and code allowed), a 20-minute extension added to
the pair's own code (30 %), and the submission running in the required
structure (10 %).

## State

Every part solved and run, on 2026-11-17, and merged into `main` as the hand-in on
2026-11-21. `./check.sh` passed then; `study/answers.sh` reruns every number of the notebook.

On 2026-11-22 the hand-in was finalised: both names in the notebook, the generated-by
lines removed from every file, and the two PDFs (the one-page notebook and the hand
proofs) printed anew from `study/pdf-sources/`. `solution/alpes-advisor/` and
`submission/alpes-advisor/` are identical apart from what `pack.sh` leaves out.
`submission/alpes-advisor/` is the tree to zip and upload, rebuilt by `submission/pack.sh`.

## Layout

```
check.sh                     runs every part and lists what is missing
CONTRIBUTING.md              how the pair shares the repository
handout/                     the statement as a PDF, its text, and the starter zip
solution/alpes-advisor/      the starter unpacked: the hand-in, in its required tree
  data/small/ data/medium/   provided facts (.pl, .lp, CSV); never edited
  fol/axioms.md              Part 1
  resolution/kb.py           provided: propositional extract of n entities
  resolution/resolution.py   Part 2: resolve() and prove(), three strategies
  resolution/hand-proofs.*   Part 2 by hand: the .md text and the .pdf handed in
  prolog/rules.pl            Part 3: the required predicates, exact names
  asp/*.lp                   Part 4: params, stay, default, quality
  notebook/notebook.md       the one-page notebook; notebook.pdf is the copy handed in
submission/                  pack.sh copies only the allowed items into alpes-advisor/, to zip
study/                       outside the hand-in tree: answers.pl and answers.sh rerun
                             every notebook number; extensions/ holds ten practice
                             extensions, each solved and run; pdf-sources/ holds the
                             HTML the two PDFs are printed from
```

The statement wants the hand proofs of Part 2 in `resolution/` as a scan or PDF:
`hand-proofs.pdf` is that PDF, and only it is handed in.

## What the handout provides

The statement is a page of the course site, printed to `handout/project.pdf`
with its text in `handout/project.txt`. The zip carries the data, `kb.py`, the
`resolution.py` skeleton and stub files for the other parts.

| Part | Asks |
|---|---|
| 1, first-order logic | Axiomatise transitivity, symmetry, one department per commune, a commune per summit; formalise E1–E4; show {transitivity, I, S} has only infinite models |
| 2, resolution | Clausal form and two unifications by hand, a refutation by hand; then `resolve` and `prove` with naive, set-of-support and unit strategies, measured at n = 10, 12, 14 |
| 3, Prolog | Closures, aggregates (`setof`, `aggregate_all`), bounded and tabled reachability, negation as failure, missing data and inconsistency detection |
| 4, ASP | A `k`-resort stay maximising altitude, a default rule with exceptions, data-quality atoms; brave and cautious consequences |
| Notebook | Every numerical answer, a comparison table of the three reasoners, the axioms |

## Running it

Python 3.10+, SWI-Prolog 9+ and clingo 5.5+. The `m1ai` environment declares
clingo; SWI-Prolog is the system one. Elsewhere, `pip install clingo`.

`./check.sh` runs every part with the statement's commands, on a copy of the
hand-in tree, and lists what is still missing. Run it before merging into
`main`; how the two of us share the repository is in `CONTRIBUTING.md`.

```bash
conda activate m1ai
./check.sh
cd solution/alpes-advisor
swipl data/small/facts.pl prolog/rules.pl
clingo data/small/facts.lp asp/params.lp asp/stay.lp 0 --opt-mode=optN
python resolution/kb.py data/small/facts.pl 10      # writes extract_10.txt here
python resolution/resolution.py extract_10.txt prove "LocatedIn(aiguille_croche,auvergne_rhone_alpes)" sos
```

## Where the explanation lives

This folder holds code. The concepts are in the Notes vault under `S7/Logic/`,
beside the labs they draw on: Lab 3 for resolution, Lab 6 for Prolog, Lab 7
for ASP.
