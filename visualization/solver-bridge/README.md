# solver-bridge/: the Node programs between the page and the solver

The Node programs that run the solver's own programs for the page, built with Node's own modules only, no package.

| File | Role |
|---|---|
| `check-against-solver.js` | the test: on every instance, the page's length against the one `build/TSPsolver` prints |
| `page-scripts.js` | loads the page's plain scripts into one Node context, so these programs run the page's own code |

The translation of a `.tsp` is written once, in `../graphs/translate-to-graphs.js`; the programs here call it.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
