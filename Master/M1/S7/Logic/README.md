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

Later sessions are added as they are taught.

## Setting up

One conda environment for the course, `m1ai-logic`, described by
[environment.yml](environment.yml); it registers the Jupyter kernel of the same
name, which the notebooks and the books run on. It holds what Lab 3's staff
`requirements.txt` lists, so the staff's `.venv` script is not needed:

```bash
conda env create -f environment.yml
conda activate m1ai-logic
```

## Folder structure

Each lab keeps its own `handout/`: whatever the staff shipped for that piece of
work sits beside the work itself. `.publishignore` withholds all of them, so what
a folder shows is my work — a README saying what it asks in my own words, the
completed notebook in `solution/`, and its explained book in `solution-explained/`.

```
Logic/
|-- environment.yml            <- the course env, m1ai-logic
|-- Lab3-sat-and-dpll/
|   |-- handout/               <- subject notebook, setup PDF, requirements.txt, setup.sh, setup.ps1
|   |-- solution/              <- the subject notebook completed and executed, the hand-in
|   |-- solution-explained/    <- the Quarto book that explains it, task by task
|   |-- README.md
```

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
