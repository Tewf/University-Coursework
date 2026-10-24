# tours/: copies of the tours chosen from the local disk, for a moment

The tours the page's server copies here when a tour is chosen from the local disk, so its + can suggest it again: data only, momentary, empty at rest but for this README and the `.gitignore`.

| File | Role |
|---|---|
| `.gitignore` | keeps every copy out of git |
| `README.md` | this page |

A copy is written by `solver-bridge/posted-files.js` and lasts as long as the server, like the graph files of `graphs/`. It is marked on its first line, a TSPLIB comment every tour reader passes by: `COMMENT : a copy kept by the tour viewer's server, solver-bridge/posted-files.js, momentary`; it names no folder, so it stays true wherever the page moves. A server removes every marked copy when it starts and when it ends; a tour put here by hand, without the mark, is never overwritten or removed.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
