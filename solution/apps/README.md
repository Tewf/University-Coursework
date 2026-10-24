# apps/

One program per file: `<name>.cpp` builds the executable `<name>`, with no
CMake edit.

| File | Program |
|---|---|
| `TSPsolver.cpp` | `TSPsolver <instance> <tour> [-m <method>]`, the command line the subject specifies; an extra: a folder as `<tour>` gets `<instance>-<method>.tour` in it |
| `TSPgraph.cpp` | `TSPgraph <instance> <graph>`, an extra: the instance's graph as JSON, for the visualization page |
| `TSPmethods.cpp` | `TSPmethods <city_count>`, an extra: each method of the table described as JSON (its idea, costs, time here, limit and state), for the visualization page |

Generated with Claude Code (Anthropic) on 2026-10-06. DALIA D3, see the report.
