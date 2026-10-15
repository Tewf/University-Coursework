# Lab1: Datalog rule bases, family trees and journeys

Facts and rules in pyDatalog on three separate problems: a bank's loan policy written as 45 rules that decide for two applicants and then explain each verdict by the rules behind it; a Game of Thrones family table queried for parents, siblings, cousins and ancestors; and a table of direct French trains queried for connections, routes, the fastest route, and whether a trip is short enough to rule out flying.

## State

Done: all eighteen questions, answered in five scripts in `solution/` beside the staff's starter files, each run from that folder with pyDatalog 0.22.4 in `m1ai-intro-ai` without error, and an explained Quarto book of eight chapters. Question 1 is reading only.

- The loan base accepts p1 (rule R37) and refuses p2 (R44); with names threaded through the rules, the trails come out identical to the subject's. Three slips of the rule sheet (two misspelt predicate names, a missing parenthesis) are corrected in `loan_decision.py` and named in its header.
- The staff's loader builds 1 986 characters (1 949 distinct names in 1 989 rows, plus 37 parents with no row). Arya Stark has five siblings and three cousins; Jon Snow has 18 ancestors, one of another recorded house (Alys Karstark) and eight with none; twelve pairs are both siblings and cousins, all children of a brother and a sister.
- Grenoble's only direct train goes to Paris (169 min). The plain recursive `connected` never ends on this network; with a 400-minute horizon it does, and `path`, which refuses a city already visited, needs none. Grenoble to Lyon is 282 minutes at best, Nice to Brest 535; from Grenoble, 27 destinations go by train and 9 by plane under the six-hour rule.

Nothing is left undone.

## Layout

- `solution/` holds the hand-in, one script per group of questions, each printing its answers: `family_toy.py` (Q2, an invented family), `loan_decision.py` (Q3-4, the starter completed with p2 and rules R4-R45), `loan_decision_explained.py` (Q5, the same rules carrying their names; imports the facts of the previous file), `got_queries.py` (Q6-11, the family rules over the staff's `familyTree.py`, imported unchanged) and `trains_queries.py` (Q12-18, `Journey`, its loader and the routing rules). Beside them, the staff's `familyTree.py`, `test-pyDatalog.py` (Q3, run unchanged), `got.csv` and `trains.csv`, which the scripts read.
- `solution-explained/` holds the Quarto book: eight chapters following the three parts of the subject, plus `recap.json`, and `script_excerpt.py`, which prints a stretch of a script for rules that sit at module level.

## What the handout provides

The subject, `Lab1-datalog.pdf`, and the bank's rule sheet, `Datalog-Rules.pdf`, each with a `.txt` extraction; the starter `test-pyDatalog.py` (p1's facts, three rules, one query); `familyTree.py`, a `Character` class and the loader of `got.csv`, which already answers questions 6 and 7; and the two datasets, `got.csv` and `trains.csv`. All are copied unchanged into `solution/`.

## Running it

```bash
conda activate m1ai-intro-ai
cd solution && for script in family_toy test-pyDatalog loan_decision loan_decision_explained got_queries trains_queries; do python $script.py; done && cd ..
cd solution-explained && quarto render        # the book, in _book/
```

The scripts run from `solution/`, since `familyTree.py` opens `got.csv` by a relative path.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Symbolic AI/Lab 1 - Datalog.md`, with the concepts in `First-Order Logic/Datalog.md` and `Propositional Logic/Negation in Rules and Stratification.md`.

## Source material

The subject, the rule base, the starter scripts and the datasets are by Sylvain Bouveret (Grenoble INP, UGA)
and are **not redistributed here**: see [NOTICE](../../../../../../NOTICE).
They sit in `handout/` beside their `.txt` extractions and are copied into `solution/`, and `.publishignore`
keeps `handout/`, the starter scripts and the datasets out of this copy.
