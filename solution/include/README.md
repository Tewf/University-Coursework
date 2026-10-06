# include/

The public headers of the library. Each one says, in its comments, what every
function takes, returns and guarantees, then how it works as pseudocode, so
the headers alone read as the design. `src/` holds one `.cpp` per header, in
the same folders.

| Path | Holds |
|---|---|
| [`DataStructures/`](DataStructures/) | the graph, the tour and the subsets every method works on |
| [`InstanceReaderWriter/`](InstanceReaderWriter/) | `.tsp` files in, `.tour` files out |
| `SolvingMethods.h` | the table of methods behind `-m`, and the signature they share |
| [`SolvingMethods/`](SolvingMethods/) | one header per method |
| `DistanceFunctions.h` | the TSPLIB 95 distances between two cities: EUC_2D, GEO, ATT |

A header sits beside the folder it introduces (`SolvingMethods.h` next to
`SolvingMethods/`), the way Boost lays out `graph.hpp` and `graph/`.
