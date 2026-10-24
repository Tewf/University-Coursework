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

## How a header is written, and when its `.cpp` follows

The work goes from the goal down to the machine in three steps, and no step
is left until it is as simple as it can be.

1. **The goal, in `apps/`.** The program says what the project does in the
   words of the problem and nothing else: read an instance, solve it, write
   the tour. It reads without a header open.
2. **The design, here.** First the names and the shapes: what each thing
   *is*, before what it holds. A method's result is a tour, so `Tour` is "the
   order in which the cities are visited"; that it holds a vector of int is a
   decision for later. The tree of folders and the tables of these READMEs
   are the class diagram, UML in prose: one role per header, one header per
   role, under the repository's ergonomic conventions. Then, under each
   declaration, the claim it rests on, with the recurrence or the invariant,
   the cost and the source that settles it, and its steps as pseudocode that
   names only things declared in headers. Nothing of the machine yet: no
   widths, no bytes, no layout in memory. The pseudocode is done when no step
   can be split or merged without saying less.
3. **The lines, in `src/`.** Only then is a `.cpp` written, and it is close
   to mechanical: each step becomes the lines under it, and the machine's
   facts enter here, the `std::vector<int>`, the `long long`, the matrix
   copied once because it is read `n^2 2^n` times. When a fact of the machine
   decides a contract, it is a named constant in the header, like the
   Held-Karp size limit, never a number in a `.cpp`. Until a header's
   pseudocode is settled, its `.cpp` throws `std::logic_error`, as
   [`src/`](../src/) says.

The payoff is that a header reads like a query and `src/` like its plan: once
the design is settled, writing the implementation can be handed over, to a
partner or to an AI on named elements. Here it stayed D2 by choice: the
pseudocode is written by hand, the AI turns it into lines, and every line is
reviewed before it is committed, as the report's AI-use section declares. A
file that carries no such line was written without AI: D0 by default.

Generated with Claude Code (Anthropic) from 2026-10-06 to 2026-10-18. DALIA D3, see the report.
