# reading/: the solver's files, turned into data

Turns what the solver writes, and what is pasted by hand, into checked data the panels use: graphs, their weights, tours.

| File | Role |
|---|---|
| `graph-file-reader.js` | a graph file, written by `build/TSPgraph`, turned into a checked graph; a file that is not one is said so |
| `graph-weights.js` | the weight between two cities, and the length of a tour, from the file's weights |
| `tour-reader.js` | a `.tour` file turned into positions, with its checks |
| `tour-instance-names.js` | the instance names a tour's name points to, in order: as it is, then without its method, `berlin52-trivial` then `berlin52`; the server reads the same file |
| `pasted-tour-reader.js` | a tour pasted by hand turned into positions, with the same checks as a file |
| `server-requests.js` | the page's requests to its own server, when served: translate a `.tsp`, copy a local tour, list and load suggestions, the solver's methods, a solve; the page's only `fetch()` calls, each after the version handshake, `GET /version`, and each answer that is not JSON said in words, never a parser's message |

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
