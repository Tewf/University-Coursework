# tests/

Google Test, one file per unit under test; every `.cpp` here joins the
`tests` program and CTest at the next build. Run them with
`ctest --preset debug`, or `./build/debug/tests` for Google Test's report.

| File | Tests |
|---|---|
| `test_graph.cpp` | `Graph` and its storages, on the subject's four-city example |
| `test_adjacency_matrix.cpp` | the lower-triangle storage |
| `test_subset.cpp` | `Subset` and its iterators |
| `test_tour.cpp` | `Tour` |
| `test_instance_reader.cpp` | reading explicit and coordinate instances, refusing missing or short files |
| `test_tour_writer.cpp` | the TOUR output format |
| `test_graph_writer.cpp` | the graph file for the visualization page, on the four-city example |
| `test_method_descriptions.cpp` | the methods described for the page: one per row of the table, trivial's costs, Held-Karp's counts and limit, the time of a step and each method's time from it |
| `test_solving_methods.cpp` | the method table and the trivial method |
| `test_held_karp.cpp` | the memory-sized limit of Held-Karp |
| `test_distance_functions.cpp` | the three distance functions against the specification, GEO against burma14's published optimum |

Generated with Claude Code (Anthropic) on 2026-10-06 and 2026-10-17. DALIA D3, see the report.
