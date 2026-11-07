# Algorithmic Problem Solving

> [Lire en français](README.fr.md)

**Course:** Algorithmic Problem Solving, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes
**Teaching staff:** Nguyen Kim Thang (responsable), with Enikő Kevi and Lorena León on the projects

The course is taught by *apprentissage par problème*: four APP projects, each
solved by a group across several sessions. Implementing one is optional — which
is exactly why all four have a folder here waiting, statement included. When a
project is worth coding, the place to code it already exists.

The two tutorials and the past exam are not here. They are worked on paper and
hand in nothing, so they live in the notes vault with the rest of the course.

## The projects

| Folder | Problem | Solved with | Code |
|---|---|---|---|
| [APP1-maze/](APP1-maze/) | Generate a random maze by recursive division, then find the unique path to its exit | Divide and conquer, binary trees, traversals | skeleton provided; C, C++ and Python |
| [APP2-candy-crush/](APP2-candy-crush/) | Candy Crush | Where greedy fails, then dynamic programming | Python |
| [APP3-scheduling/](APP3-scheduling/) | School scheduling | Maximum flow, minimum cut, reduction | Python |
| [APP4-hole-drilling/](APP4-hole-drilling/) | Hole drilling | Minimum spanning tree, 2-approximation of the tour | Python |

## APP1 — Be Amazed

The one subject that ships code. A maze built by dividing an area with a full
wall bearing one door, then recursing on each half, is a binary tree — which is
the point of the exercise: its generation is divide and conquer, its solving is a
tree traversal, and its cost analysis is the recurrence that falls out.

The provided skeleton, unpacked as downloaded in
`APP1-maze/handout/code/`, is `main.c`, `maze.h`,
`svg.c/.h` and a `Makefile` that compiles with `gcc -g -Wall -O0 -Werror`. It is
deliberately incomplete: `maze.c`, holding `maze_random()` and `maze_svg()`, is
the part to write.

```bash
(cp -r APP1-maze/handout/code /tmp/maze-code && cd /tmp/maze-code && make)  # fails until maze.c exists
(cd APP1-maze/solution/implementation/c && make && make test)  # the implementation done here
```

Two things to expect on a first build. `make` cannot succeed before `maze.c`
exists, since `main.c` calls both of its functions. And `main.c` as shipped
declares an `unsigned int len;` it never uses, which `-Wall -Werror` turns into
an error under gcc 13.3 — that line has to go even once `maze.c` is there.

## Folder Structure

Each project keeps its statement in `handout/`, beside a `.txt` extraction that
makes it greppable next to the work. `.publishignore` withholds every one of them,
so what a folder shows on GitHub is my work and nothing else: a README saying
what it asks, in my words, and the code once there is some.

```
AlgorithmicProblemSolving/
|-- APP1-maze/
|   |-- handout/               <- the subject PDF beside its .txt extraction, and
|   |                             code/, the provided C skeleton, unpacked
|   |-- README.md              <- the ask in my words
|   |-- solution/
|   |   |-- report/            <- the deliverable, one LaTeX folder per section
|   |   |-- implementation/    <- generation, both solvers, tests, benchmark: c/, cpp/, python/
|   |   |-- animation/         <- the Manim film, five chapters in the report's order
|-- APP2-candy-crush/
|   |-- handout/  README.md
|   |-- solution/
|   |   |-- report/            <- the deliverable, one LaTeX folder per section
|   |   |-- implementation/    <- every solver, its tests and benchmark, in Python
|   |   |-- animation/         <- the Manim film of the earlier five-method version
|   |   |-- animation-iterative/  <- two films stepping through the iterative DP
|-- APP3-scheduling/           <- solved: solution/report/ and solution/implementation/ (Python)
|-- APP4-hole-drilling/        <- solved: solution/report/ and solution/implementation/ (Python)
```

## Where the explanations live

Not here. The concepts each subject needs — divide and conquer, the master
theorem, tree traversals, dynamic programming, flows and cuts, spanning trees,
approximation ratios — are written up in a separate Obsidian vault, one note per
concept, alongside the lecture slides they come from and the paper solutions —
tutorials and exam included. Each subject there maps its questions to the
concepts they need, and what this course shares with Operations Research, linear
programs and flows, has a layer of its own there (Shared - Linear Programs and
Flows: formulating, recognising the model, when the relaxation is exact). A
comment here that starts teaching theory belongs in that note instead.

## Source material

The subjects, and the C skeleton provided with APP1, are **not redistributed
here**: see [NOTICE](../../../../NOTICE). They stay with the work on the private side in each `handout/`
directory, and `.publishignore` withholds both them and the skeleton from this copy. What is committed is my own work.
