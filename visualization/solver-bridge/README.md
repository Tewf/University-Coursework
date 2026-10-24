# solver-bridge/: the Node programs that run TSPgraph for the page

The Node programs that run the solver's own TSPgraph for the page, built with Node's own modules only, no package.

| File | Role |
|---|---|
| `translate-to-graphs.js` | the one translation: a `.tsp` into a graph file through `build/TSPgraph`; as a command, it translates what is dropped into `../graphs/` |
| `serve-page.js` | serves `visualization/` on 127.0.0.1, and translates a `.tsp` the page posts to `/translate` |
| `posted-files.js` | what the page posts: a `.tsp` to translate into `../graphs/`, a local tour to copy into `../tours/`; the session's files |
| `file-listing.js` | the files the page may suggest, by their path in the project: graphs by creation, tours by last access; read-only |
| `session-files.js` | the files one server session writes into `../graphs/` and `../tours/`: recorded, and removed when it ends |

The two checks that drive these programs, and `page-scripts.js`, which both checks and the server use, sit one level up: each file sits where its imports only reach down, or up to the folder that holds them all.

## The server, in plain words

- It listens on 127.0.0.1 only, so no other machine can reach it; the port is `server.port` in `viewer-settings.js`.
- It serves only the page's files under `visualization/`, and, read-only under `/files/`, the graph files of `graphs/`, the tours of `tours/` and those under `out/tours/`, for the suggestions; any other path, a hidden file, or a file of another kind there is "not found".
- It translates a `.tsp` whose name holds only letters, digits, dots, dashes and underscores, up to 20 MB, and runs TSPgraph directly, never through a shell.
- What it writes into `graphs/` lasts as long as it runs: Ctrl+C, SIGTERM or a normal exit removes it, and says what it removed. A server killed before it could clean leaves a record, and the next one removes what that record lists, and says so.
- It never overwrites or removes a file it did not write: a `.tsp` whose graph file someone else put there is refused, and that file left alone.
- **Why it checks where a request comes from.** It has no login, and every web page open in the browser can make the browser send it a request. So a request that names its origin or its referring page must name this server's own page, and must be addressed to this server by name; otherwise it is refused. A request that names neither, from curl or a script on this machine, is let through.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
