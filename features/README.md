# features/: the extras, beyond what the subject asks

The extras of the project, beyond the specification that `solution/` implements: each in a folder of its own, with its README.

| Extra | Role |
|---|---|
| [`visualization/`](visualization/README.md) | the TSP tour viewer: a page that draws the solver's tours over its instances, one panel per instance, with the server that translates a `.tsp` for it and the checks that hold it to the solver |
| `../solution/apps/TSPgraph.cpp` | writes an instance's graph as JSON for the viewer. The one extra that lives in `solution/`, because the solver's own build makes it, from the solver's own reader; it feeds `visualization/` |

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
