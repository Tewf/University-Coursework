# graphs/: where the page's graph files live

The graph files the page reads: data only, generated, no code.

| File | Role |
|---|---|
| `.gitignore` | keeps everything else here out of git: the graphs are generated, and pr1002's alone is 3 MB |
| `README.md` | this page |

The one command that fills this folder, from the project root, after `bash build-TSPsolver.sh`:

```bash
node visualization/check-against-solver.js
```

It writes the graph of every instance under `solution/TSP-instances/` here, as `<name>.json`.
For an instance of your own, drop its `.tsp` here and run `node visualization/solver-bridge/translate-to-graphs.js`: it writes `<name>.json` beside it, and reports any other file "not supported format".
A translated graph carries `"translatedFrom": "<name>.tsp"`, and the page marks it beside the instance's name.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
