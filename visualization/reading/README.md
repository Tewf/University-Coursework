# reading/: the solver's files, turned into data

Turns what the solver writes, and what is pasted by hand, into checked data the panels use: graphs, their weights, tours.

| File | Role |
|---|---|
| `graph-file-reader.js` | a graph file, written by `build/TSPgraph`, turned into a checked graph; a file that is not one is said so |
| `graph-weights.js` | the weight between two cities, and the length of a tour, from the file's weights |
| `tour-reader.js` | a `.tour` file turned into positions, with its checks |
| `pasted-tour-reader.js` | a tour pasted by hand turned into positions, with the same checks as a file |
| `file-picking.js` | the page's file pickers: opened by their +, the files picked read as text one by one |
| `translation-request.js` | asks the page's own server to translate a picked `.tsp`, when the page is served; the page's only `fetch()` |

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
