# Graph/

The storages behind `Graph.h`. They answer the same questions and differ in
what they keep in memory, so the reader picks the cheapest one for the file.

| Header | Is | Space |
|---|---|---|
| `CompleteGraph.h` | the subclass that is complete by construction and refuses to become otherwise | |
| `CompleteMatrixGraph.h` | a complete graph with every weight stored: explicit-weight instances, and the fastest to read | n² / 2 |
| `CoordinatesGraph.h` | a complete graph of cities whose weights are computed on demand: coordinate instances | n |
| `AdjacencyListGraph.h` | any graph, complete or not | n + m |
| `SubgraphView.h` | the subgraph of another graph on a subset of its vertices, read through it, copying nothing | k |
| `AdjacencyMatrix.h` | the lower-triangle matrix `CompleteMatrixGraph` stores its weights in | n² / 2 |

Every storage has `copy()`, which copies deeply; `AdjacencyListGraph` and `CompleteMatrixGraph` also have a constructor from any other `Graph`. Copying a `SubgraphView` gives an `AdjacencyListGraph`, since a view cannot be copied without its parent.

Generated with Claude Code (Anthropic) on 2026-10-06 and 2026-10-17. DALIA D3, see the report.
