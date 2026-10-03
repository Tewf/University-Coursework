# Lab1: Datalog rule bases, family trees and journeys

Facts and rules in pyDatalog, from a bank's loan-approval rule base to a Game
of Thrones family tree to shortest train journeys across France.

## State

Done: all eighteen questions, answered in five scripts at the lab root and run
with pyDatalog 0.22.4 in `m1ai-intro-ai`, each without error. Question 1 is
reading only. The rule sheet's three slips (two misspelt predicate names and a
missing parenthesis) are corrected in `loan_decision.py` and named in its header.

| File | Questions | What it is |
|---|---|---|
| `family_toy.py` | 2 | an invented family, `parent` and `grandParent` |
| `test-pyDatalog.py` | 3 | the staff's starter, run unchanged |
| `loan_decision.py` | 4 | a copy of `test-pyDatalog.py`, completed with p2 and rules R4-R45 |
| `loan_decision_explained.py` | 5 | the same rules with an explanation argument; imports the facts above |
| `familyTree.py` | 6-7 | the staff's `Character` class and loader, imported unchanged |
| `got_queries.py` | 8-11 | parents, siblings, cousins and ancestors over `got.csv` |
| `trains_queries.py` | 12-18 | `Journey`, its loader, and the routing rules over `trains.csv` |

## What the handout provides

`Lab1-datalog.pdf` is the subject; `Datalog-Rules.pdf` is a separate rule
base referenced from question 4. `familyTree.py` and `test-pyDatalog.py` are
starter scripts, and `got.csv`/`trains.csv` are the datasets they load.
`familyTree.py` already builds the family-tree objects; the predicates it
asks for go in a module of my own that imports it, never inside the staff's
file itself.

## Running it

```bash
conda activate m1ai-intro-ai
```

`pyDatalog` is already declared in the course's `environment.yml`. Each script
prints its answers; run them from this folder, since `familyTree.py` opens
`got.csv` by a relative path:

```bash
python family_toy.py
python test-pyDatalog.py
python loan_decision.py
python loan_decision_explained.py
python got_queries.py
python trains_queries.py
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Symbolic AI/Lab 1 - Datalog.md`.
## Source material

The subject and the rule base are by Sylvain Bouveret (Grenoble INP, UGA)
and are **not redistributed here**: see [NOTICE](../../../../../../NOTICE).
They sit in `handout/` beside their `.txt` extractions, and `.publishignore`
keeps that directory, the starter scripts and the datasets out of this
copy.
