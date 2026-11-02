# SolvingMethods/

One header per solving method, grouped by what it guarantees. Each header is
the method's algorithm specification, in the parts of
[the shape](https://github.com/Tewf/reader-ergonomics-software-design/blob/master/shapes/algorithm-specification.md)
(why there: [decision 0004](../../../decisions/0004-algorithm-specifications-live-in-the-headers.md)).

| Header | Method |
|---|---|
| `Exact/HeldKarp.h` | Held-Karp's dynamic programme: the optimal tour, for small instances |
| `Heuristics/Trivial.h` | the cities in index order, to test the chain from file to file |
| `Heuristics/RandomTour.h` | a random tour from city 0, seeded: the score of no method at all |
| `Heuristics/NearestNeighbour.h` | from city 0, always the closest city left |
| `Heuristics/GreedyEdge.h` | the shortest edges first, kept while they form paths |
| `Heuristics/FurthestPairInsertion.h` | our heuristic: the two furthest cities first, then the farthest city left, inserted where it costs least; planned, not written |

Adding a method: its header here, its `.cpp` under `src/SolvingMethods/`, and
one row in the table of `src/SolvingMethods.cpp`, plus its `#include` in
`SolvingMethods.h`. Nothing else changes.

`MethodDescriptions.h`, beside the methods, is not one: an extra, it describes
each method of the table for the visualization page (its idea, costs, limit
and state). A new method appears there by itself; its idea and costs are one
row of the table in `src/SolvingMethods/MethodDescriptions.cpp`.

Generated with Claude Code (Anthropic) on 2026-10-06, 2026-10-17 and 2026-11-02. DALIA D3, see the report.
