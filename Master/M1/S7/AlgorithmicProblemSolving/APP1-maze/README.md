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
- `solution-explained/` holds the explained Quarto book, [`solution-explained/`](solution-explained/): one section per problem, what was asked, what was done and why, the generator and both solvers shown from `implementation/python/` and run, the mazes drawn inline, then the tests, the benchmark, and the check that the C, C++ and Python versions write the same SVG.

## What the handout provides

A C skeleton, `handout/code-as-downloaded.tar.gz`, which unpacks to
`maze/code/`: `main.c`, `maze.h`, `svg.c`, `svg.h` and a `Makefile`. It leaves
`maze.c` to write. The implementation in `solution/implementation/` does not
build on it: each version has its own `main`, header and SVG writer.

## Running it

```bash
cd solution/implementation/c && make     # or cpp/ the same way; python/ needs no build
./maze 24 16 7 maze.svg   # width height seed output
./benchmark 200           # the report's measurements
make test                 # 1121 assertions
```

The book imports the Python version and builds the C and C++ ones: render it with `quarto render` from `solution-explained/`; its cells run on the kernel "Python (m1ai-programming)", and its output `_book/` is committed and served by the site.

The provided C skeleton is not built. It is kept in `handout/` as it was
downloaded; the course [README](../README.md) says what keeps a first build of
it from succeeding.

## Where the explanation lives

Not here. The concept note for it is in the Notes vault, under
`S7/Algorithmic Problem Solving/Projects/APP1 - Maze.md`.

## Source material

The subject, and the C skeleton listed above, are by Nguyen Kim Thang, Enikő
Kevi and Lorena León (UGA) and are **not redistributed here**: see
[NOTICE](../../../../../NOTICE). Both sit in `handout/`, which this copy
leaves out: the subject as a PDF beside its `.txt` extraction, and the
skeleton as the archive it was downloaded as.
