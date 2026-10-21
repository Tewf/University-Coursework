# APP4 hole drilling — implementation, in Python

Every drilling order the report discusses, the exact solver that measures them
on small boards, and the two scripts that produce the report's numbers.
Python ≥ 3.10; standard library throughout, except the minimum-weight perfect
matching of Christofides' algorithm, taken from `networkx` (in the `m1ai`
environment): every other order runs without it.

| File | Role |
|---|---|
| `board.py` | a board as points of the plane, the Euclidean distance (it satisfies the triangle inequality, which the proofs need), the length of a closed tour, random boards |
| `families.py` | the two families the report argues on, with their comparison tours: two columns for the row order, the doubling column for the nearest-hole rule |
| `spanning_tree.py` | Prim's algorithm on the complete graph of the holes, written by hand, and the tree as edges, weight and neighbour lists |
| `walks.py` | the depth-first walk of a tree (the Euler tour of the doubled tree), Hierholzer's Euler circuit of a multigraph, and the shortcut of a walk into a tour |
| `tours.py` | the orders: row order, nearest hole, double tree, Christofides, and the exact Held-Karp tour for a dozen holes or fewer; the tree weight as the lower bound |
| `tests.py` | each order visits every hole once; the cut property on every tree edge; double tree ≤ 2 × tree and ≤ 2 × optimum, Christofides ≤ 1.5 × optimum on small boards; Held-Karp against brute force; the two families' closed forms |
| `benchmark.py` | the report's tables: the four orders on random boards of 100 holes against the tree bound, of 10 holes against the optimum, and on the two families |

Tunables (seeds, board sizes, counts) sit in one block at the top of `tests.py`
and `benchmark.py`; the library modules take theirs as parameters.

## Running it

```bash
python tests.py       # a second
python benchmark.py   # a few seconds; lengths and ratios depend on the seed only, seconds on the machine
```
