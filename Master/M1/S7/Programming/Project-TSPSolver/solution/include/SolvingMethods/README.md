# SolvingMethods/

One header per solving method, grouped by what it guarantees. Each declares
the method's function with its contract and plans it in pseudocode.

| Header | Method |
|---|---|
| `Exact/HeldKarp.h` | Held-Karp's dynamic programme: the optimal tour, for small instances |
| `Heuristics/Trivial.h` | the cities in index order, to test the chain from file to file |
| `Heuristics/FurthestPairInsertion.h` | our heuristic: the two furthest cities first, then the farthest city left, inserted where it costs least; planned, not written |

Adding a method: its header here, its `.cpp` under `src/SolvingMethods/`, and
one row in the table of `src/SolvingMethods.cpp`, plus its `#include` in
`SolvingMethods.h`. Nothing else changes.

`MethodDescriptions.h`, beside the methods, is not one: an extra, it describes
each method of the table for the visualization page (its idea, costs, limit
and state). A new method appears there by itself; its idea and costs are one
row of the table in `src/SolvingMethods/MethodDescriptions.cpp`.

Generated with Claude Code (Anthropic) on 2026-10-06 and 2026-10-17. DALIA D3, see the report.
