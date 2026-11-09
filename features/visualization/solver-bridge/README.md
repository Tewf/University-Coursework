# solver-bridge/: the Node programs that run TSPgraph for the page

The Node programs that run the solver's own TSPgraph for the page, built with Node's own modules only, no package.

| File | Role |
|---|---|
| `translate-to-graphs.js` | the one translation: a `.tsp` into a graph file through `build/TSPgraph`; as a command, it translates what is dropped into `../graphs/` |
| `serve-page.js` | serves the page's folder on 127.0.0.1, and translates a `.tsp` the page posts to `/translate` |
| `posted-files.js` | what the page posts: a `.tsp` to translate into `../graphs/`, a provided instance to translate by its name, or by a tour's name with its method, a local tour to copy into `../tours/` |
| `file-listing.js` | the files the server may hand the page, read-only: the suggestions by path (graphs by creation, tours by last access), and a provided instance by its name, `dantzig42`, or a tour's, `dantzig42-trivial` (`../reading/tour-instance-names.js`) |
| `momentary-files.js` | the momentary files of `../graphs/` and `../tours/`: those the session wrote, and every marked translation or copy; removed at start and at end |
| `page-version.js` | the version of the page's code, one hash of its `.html`, `.js` and `.css` files: the server takes it at start and tells it with the files' own now, `GET /version`, so a page served by an older server can say so |
| `solver-runs.js` | the solver's own programs run for the page, directly, never through a shell: `build/TSPmethods` for `GET /methods?cities=<n>&instance=<name>`, each method with its time here and the largest size it fits, and the folder to offer for a tour of the instance; `build/TSPsolver` for `POST /solve?instance=<name>&method=<name>&output=<path>` |

The two checks that drive these programs, and `page-scripts.js`, which both checks and the server use, sit one level up: each file sits where its imports only reach down, or up to the folder that holds them all.

## The server, in plain words

- It listens on 127.0.0.1 only, so no other machine can reach it. The port is `server.port` in `viewer-settings.js`.
- It serves only the page's files under its own folder, and, read-only under `/files/`, the graph files of `graphs/`, the tours of `tours/` and those under `out/tours/`, for the suggestions. Any other path, a hidden file, or a file of another kind there is "not found".
- It translates a `.tsp` whose name holds only letters, digits, dots, dashes and underscores, up to 20 MB, and runs TSPgraph directly, never through a shell.
- What it writes into `graphs/` and `tours/` lasts as long as it runs: Ctrl+C, SIGTERM or a normal exit removes it, and says what it removed. So does every marked file there, a translated pair or a tour copy, whoever wrote it, and at start too: what an older or killed server left goes then, and is said.
- It never overwrites or removes a file without the mark, put there by hand: a `.tsp` whose unmarked graph file is there is refused (409), and that file left alone.
- It solves only as the solver can and only into `out/`: the method must be one `build/TSPmethods` lists. The instance is the `.tsp` the graph came from, its copy in `graphs/`, else the provided instance of its name. The output, a folder ending with `/` or a `.tour` file, must lie inside the project's `out/` once every `..` and link is resolved. Past `server.solveTimeLimitSeconds` in `viewer-settings.js`, 60 s, or `--solve-time-limit`, the solver is killed and the page told. The answer carries the solver's printed line, the tour's path and its text.
- **Why it tells its version.** A server keeps running the code it started with while the page's files change under it. Three times, a page asked an older server for something it did not know yet. So the server hashes the page's code at start, the one source of the version, and `GET /version` answers that hash and the files' hash now: different, the files are newer than the server. The page asks once, before any other request. On a mismatch, or no answer at all from a server older than the question, it says at the top "the server is older than this page: stop it (Ctrl+C) and start it again". Every part that needs the server then says the same instead of failing. The checks' own files are left out of the hash.
- **Why it checks where a request comes from.** It has no login, and every web page open in the browser can make the browser send it a request. So a request that names its origin or its referring page must name this server's own page, and must be addressed to this server by name; otherwise it is refused. A request that names neither, from curl or a script on this machine, is let through.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
