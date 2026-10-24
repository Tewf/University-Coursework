# solver-bridge/: the Node programs between the page and the solver

The Node programs that run the solver's own programs for the page, built with Node's own modules only, no package.

| File | Role |
|---|---|
| `serve-page.js` | serves `visualization/` on 127.0.0.1, and translates a `.tsp` the page posts to `/translate` |
| `check-against-solver.js` | the test: on every instance, the page's length against the one `build/TSPsolver` prints |
| `check-page-server.js` | the test: starts the server on a free port, tries what it must serve, translate and refuse |
| `page-scripts.js` | loads the page's plain scripts into one Node context, so these programs run the page's own code |

The translation of a `.tsp` is written once, in `../graphs/translate-to-graphs.js`; the programs here call it.

## The server, in plain words

- It listens on 127.0.0.1 only, so no other machine can reach it; the port is `server.port` in `viewer-settings.js`.
- It serves only the files under `visualization/`; any other path is "not found".
- It translates a `.tsp` whose name holds only letters, digits, dots, dashes and underscores, up to 20 MB, and runs TSPgraph directly, never through a shell.
- **Why it checks where a request comes from.** It has no login, and every web page open in the browser can make the browser send it a request. So a request that names its origin or its referring page must name this server's own page, and must be addressed to this server by name; otherwise it is refused. A request that names neither, from curl or a script on this machine, is let through.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
