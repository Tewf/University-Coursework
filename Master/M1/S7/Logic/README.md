# Logic for Artificial Intelligence

> [Lire en français](README.fr.md)

**Course:** Logic for Artificial Intelligence, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes
**Course site:** <https://m1ai-logic-b65219.gricad-pages.univ-grenoble-alpes.fr/>, published under CC BY-SA 4.0; the decks name no author

Eight sessions running one question, $KB \models \alpha$, through a different
method each week. Sessions 1 and 2 are pen-and-paper tutorials and leave nothing
to run; this folder starts at session 3, the first one that ships code.

## The labs

| Folder | Problem | Solved with | Provided |
|---|---|---|---|
| [Lab3-sat-and-dpll/](Lab3-sat-and-dpll/) | Write a DPLL solver, check it against Z3, find the 3-SAT phase transition, encode graph colouring in CNF, instrument forward chaining | Python, Z3, matplotlib | subject notebook, `requirements.txt`, the two setup scripts |
| [Lab6-prolog-and-datalog/](Lab6-prolog-and-datalog/) | Query a family tree by SLD-resolution and read its tracer, write list predicates, make reachability terminate on a cyclic graph, use negation as failure, turn a left-recursive rule into Datalog with tabling | SWI-Prolog | the lab PDF |
| [Lab7-answer-set-programming/](Lab7-answer-set-programming/) | Answer set programs in clingo: stable models, generate and test, optimisation, the cost of grounding | clingo | the lab PDF |

Later sessions are added as they are taught.

## The project

[Project/](Project/README.md), Alpes Advisor: one knowledge base about the French
Alps run through first-order logic, propositional resolution, Prolog and ASP,
done in pairs and due 22 November 2026. The staff ship a statement page and a
starter zip with the data.

## Setting up

The course runs in `m1ai`, the M1 environment, whose Jupyter kernel of the same
name the notebooks run on. It holds what Lab 3's staff
`requirements.txt` lists, so the staff's `.venv` script is not needed. It is
declared in
[`Master/M1/environment/`](../../environment/README.md), which builds it from locks,
the same on every machine:

```bash
../../environment/install-environments.sh m1ai   # once per machine
conda activate m1ai
```

How to run Prolog, Datalog and clingo, from the terminal and in VS Code:
[running-prolog-datalog-and-asp.md](running-prolog-datalog-and-asp.md).

## Folder structure

Each lab keeps its own `handout/`: whatever the staff shipped for that piece of
work sits beside the work itself. `.publishignore` withholds all of them, so a
folder shows only my work — a README saying what it asks in my own words, the
completed notebook in `solution/`.

| Path | Role |
|---|---|
| `Lab3-sat-and-dpll/` |  |
| `Lab3-sat-and-dpll/handout/` | subject notebook, setup PDF, requirements.txt, setup.sh, setup.ps1 |
| `Lab3-sat-and-dpll/solution/` | the subject notebook completed and executed, the hand-in |
| `Lab3-sat-and-dpll/README.md` | the folder's page |
| `Lab6-prolog-and-datalog/` |  |
| `Lab6-prolog-and-datalog/handout/` | the lab PDF and its text |
| `Lab6-prolog-and-datalog/solution/` | one Prolog file per exercise |
| `Lab6-prolog-and-datalog/README.md` | the folder's page |
| `Lab7-answer-set-programming/` |  |
| `Lab7-answer-set-programming/handout/` | the lab PDF and its text |
| `Lab7-answer-set-programming/solution/` | one clingo program per question, the written answers, their check |
| `Lab7-answer-set-programming/README.md` | the folder's page |
| `Project/` |  |
| `Project/handout/` | the statement as a PDF, its text, the starter zip |
| `Project/solution/` | the starter unpacked and completed, the hand-in |
| `Project/README.md` | the folder's page |

## Where the explanations live

Not here. The Horn fragment, forward and backward chaining, DPLL and its
simplifications, CDCL, WalkSAT and the complexity boundary around SAT are each a
note in a separate Obsidian vault, beside the lecture deck they come from — as
are the two paper tutorials, which produce no code. A comment here that starts
teaching theory belongs in that note instead.

## Source material

The subject notebook, the setup guide, `requirements.txt` and the two setup
scripts are **not redistributed here**: see [NOTICE](../../../../NOTICE). They
stay with the work on the private side in their lab's `handout/`, and
`.publishignore` keeps every one of them out of this copy. What is committed is
written against them.
