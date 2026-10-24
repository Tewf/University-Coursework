# graphs/: where the page's graph files live, for a moment

The graph files the page reads: data only, momentary, empty at rest but for this README and the `.gitignore`.

| File | Role |
|---|---|
| `.gitignore` | keeps everything else here out of git |
| `README.md` | this page |

**Why momentary.** A graph file is TSPgraph's translation of a `.tsp`, rebuilt in a second from the instance, and pr1002's alone is 3 MB: keeping them would only store copies that can go stale.

| Who writes here | How long it lasts |
|---|---|
| `solver-bridge/serve-page.js`, for a `.tsp` picked in the page | until the server ends: Ctrl+C, SIGTERM or a normal exit removes what it wrote, and a server killed before it could clean has its files removed by the next one it starts |
| you, with `node visualization/solver-bridge/translate-to-graphs.js` after dropping a `.tsp` here | until you remove it: the files you put here are yours, and the server never overwrites or removes them |

`check-against-solver.js` translates into a temporary folder of its own, never here.
Each running server keeps its record here, a hidden `.serve-page-session-<process>.json` listing what it wrote.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
