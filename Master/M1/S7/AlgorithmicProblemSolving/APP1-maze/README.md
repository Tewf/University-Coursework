# APP1: Maze generation and exit-path search

A rectangle carved into a maze by repeated single-doored partitions, solved on
paper as a divide-and-conquer, binary-tree exercise; an implementation in C is
optional.

## State

Written, as the group deliverable, five authors. It is [report/](solution/report),
nine pages with figures and under eight of text, one LaTeX folder per section:
the problem and its model, the binary approach (recursive division, the tree of
divisions, the route by lowest common ancestor, worst and average case), the
graph representation and A* measured against the tree, and the conclusion. A
film in five chapters, following that order, is in [animation/](solution/animation).

Implementing it was optional; it is done anyway, in
[implementation/](solution/implementation), three times over: C11, C++20 and Python,
none with a dependency outside its standard library. The three give the same
maze from the same seed and print the same numbers.

## Layout

Two folders hold the work:

- `solution/` holds the deliverable: `report/`, `animation/`, and `implementation/`, the program three times over with its tests and benchmark.
- `solution-explained/` holds the step-by-step notebook, [`APP1-maze-explained.ipynb`](solution-explained/APP1-maze-explained.ipynb): per problem, what was asked, what was done and why, the generator and both solvers shown from `implementation/python/` and run, the mazes drawn inline, then the tests, the benchmark, and the check that the C, C++ and Python versions write the same SVG.

## What the handout provides

`main.c`, `maze.h`, `svg.c`, `svg.h` and `Makefile`, unpacked from
`code-as-downloaded.tar.gz` and set up in place. They are consumed unchanged,
not implemented into.

## Running it

```bash
cd implementation/c && make     # or cpp/ the same way; python/ needs no build
./maze 24 16 7 maze.svg   # width height seed output
./benchmark 200           # the report's measurements
make test                 # 1121 assertions
```

The notebook imports the Python version and builds the C and C++ ones: open it with the kernel "Python (m1ai-programming)", or execute it with `jupyter nbconvert --to notebook --execute --inplace APP1-maze-explained.ipynb` from `solution-explained/`.

The provided C skeleton is not built. It is kept as it was downloaded; the
course [README](../README.md) says what keeps a first build of it from
succeeding.

## Where the explanation lives

Not here. The concept note for it is in the Notes vault, under
`S7/Algorithmic Problem Solving/Projects/APP1 - Maze.md`.

## Source material

The subject, and the C skeleton listed above, are by Nguyen Kim Thang, Enikő
Kevi and Lorena León (UGA) and are **not redistributed here**: see
[NOTICE](../../../../../NOTICE). Both sit outside version control: the
subject in `handout/`, PDF beside its `.txt` extraction, and the skeleton
beside it, unchanged from how it was downloaded.
