# graphs/: where the page's graph files live

The graph files the page reads, generated here from the instances, and the script that translates what is dropped in.

| File | Role |
|---|---|
| `translate-to-graphs.js` | translates every file here that is not a `.json`: a `.tsp` through `build/TSPgraph`, the rest reported "not supported format" |
| `.gitignore` | keeps everything else here out of git: the graphs are generated, and pr1002's alone is 3 MB |
| `README.md` | this page |

The one command that fills this folder, from the project root, after `bash build-TSPsolver.sh`:

```bash
node visualization/solver-bridge/check-against-solver.js
```

It writes the graph of every instance under `solution/TSP-instances/` here, as `<name>.json`.
For an instance of your own, drop its `.tsp` here and run `node visualization/graphs/translate-to-graphs.js`: it writes `<name>.json` beside it.
A translated graph carries `"translatedFrom": "<name>.tsp"`, and the page marks it beside the instance's name.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
