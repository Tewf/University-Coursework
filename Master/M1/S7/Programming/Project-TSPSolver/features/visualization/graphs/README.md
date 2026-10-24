# graphs/: where the page's graph files live, for a moment

The graph files the page reads: data only, momentary, empty at rest but for this README and the `.gitignore`.

| File | Role |
|---|---|
| `.gitignore` | keeps everything else here out of git |
| `README.md` | this page |

**Why momentary.** A graph file is TSPgraph's translation of a `.tsp`, rebuilt in a second from the instance, and pr1002's alone is 3 MB: keeping them would only store copies that can go stale.

**Momentary by mark.** A graph file carrying `"translatedFrom"` is a translation, and the `.tsp` it names beside it goes with it, whoever wrote them.

| Who writes here | How long it lasts |
|---|---|
| the page's server, for a `.tsp` picked in the page | until the server ends: Ctrl+C, SIGTERM or a normal exit removes it |
| you, with `node features/visualization/solver-bridge/translate-to-graphs.js` after dropping a `.tsp` here | until a server starts or ends: the pair is marked, so keep your own `.tsp` elsewhere |
| you, by hand, a file without the mark | until you remove it: the server never overwrites or removes it, and a `.tsp` of that name is refused |

A server removes every marked pair when it starts, so what an older server, a killed one, or the translator left goes then; it overwrites a marked pair of the name it translates.

`check-against-solver.js` translates into a temporary folder of its own, never here.
Each running server keeps its record here, a hidden `.serve-page-session-<process>.json` listing what it wrote.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
