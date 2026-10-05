# APP1 maze — implementation, in C, C++ and Python

Generates a maze by recursive division, returning **two** structures, and finds
the route out of each — then measures what each way cost.

The same program three times, module for module. None needs anything outside
its standard library.

| Folder | Language | Built with |
|---|---|---|
| [c/](c/) | C11 — the original; the report's numbers come from it | `make`, `-Wall -Wextra -Wpedantic -Werror` |
| [cpp/](cpp/) | C++20: RAII, `std::span`, `std::unique_ptr` tree | `make`, same flags |
| [python/](python/) | Python ≥ 3.10, typed | nothing to build |

## Running it

```bash
cd c        # or cpp
make
./maze 24 16 7 maze.svg   # width height seed output
./benchmark 200           # the report's tables, 200 mazes per size
make test                 # 1121 assertions

cd python
python main.py 24 16 7 maze.svg
python benchmark.py 20    # about 45x slower than C, hence 20 seeds by default
python tests.py           # the same 1121 assertions
```

## The three agree, byte for byte

They share the random generator (xorshift64\*, same seeding) and the order of
its draws, so a seed gives the same maze in all three. They also share the
graph search's hand-written binary heap rather than `std::priority_queue` or
`heapq`, because cells reached at equal cost leave the heap in an order that
depends on the sift rule, and the cells-examined counts depend on that order.
The result: for the same arguments, `maze` prints the same text and writes the
same SVG, and `benchmark` prints the same table, in every language. To check:

```bash
c/maze 60 45 123 a.svg; cpp/maze 60 45 123 b.svg; (cd python && python main.py 60 45 123 ../c.svg)
cmp a.svg b.svg && cmp a.svg c.svg
```

## Layout

Each folder holds the same modules, under its language's extensions
(`.h`/`.c`, `.hpp`/`.cpp`, `.py`).

| Module | Role |
|---|---|
| `cell` | a cell, and the axis operations the division needs |
| `maze` | **first output**: cells, coordinates, neighbour lists |
| `region_tree` | **second output**: divisions, doors, addresses |
| `generator` | recursive division, filling both outputs at once |
| `solver` | Dijkstra on the graph; common-ancestor descent on the tree |
| `invariants` | the properties a finished maze must have |
| `svg` | drawing a maze, and a route through it |
| `main` `tests` `benchmark` | the demo, the checks, and the measurements |

Two deliberate choices. The invariants are their own module, because a
generator that checked its own work would only confirm its own assumptions. And
randomness comes from a small `xorshift` rather than `rand()`, so a seed
determines a maze on any machine.

## What it found

Both solvers return the same route, cell for cell — the maze is a spanning
tree, so there is only one. What differs is how much each examines. At
256×256, mean of 200 mazes:

| | examined |
|---|---|
| Dijkstra | 56 193 |
| A\* with Manhattan | 53 753 |
| **common ancestor on the tree** | **1 776** |

A factor of thirty, and the gap widens with size: `Theta(n^0.68)` against
`Theta(n)`.

## Where the explanation lives

Not here. The concepts are in the Notes vault under
`S7/Algorithmic Problem Solving/`, and the design decisions behind these
algorithms in `Projects/APP1 - Maze - Report Design Decisions.md` there.
