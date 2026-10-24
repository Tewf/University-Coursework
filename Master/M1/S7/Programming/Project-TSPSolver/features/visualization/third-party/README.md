# third-party/: other people's code, as published

The code the page uses and did not write, each as its author published it on npm: d3-force and the three modules it needs, on which `drawing/force-layout.js` runs its springs in 2D; and 3d-force-graph, for the drawing in 3D. These files are neither ours nor the AI's, so they carry no DALIA line; only this README is ours.

| Folder | What it is | Version | Licence | File, its SHA-256 |
|---|---|---|---|---|
| `d3-force/` | a force-directed layout: nodes moved by springs along links, ticked by a simulation | 3.0.0 | ISC, Mike Bostock | `d3-force.min.js`, `1e07b473…dff6b` |
| `d3-dispatch/` | the simulation's events, a tick or its end | 3.0.1 | ISC, Mike Bostock | `d3-dispatch.min.js`, `94b3bbdb…ba0af` |
| `d3-quadtree/` | the spatial index d3-force's collision and many-body forces use; the springs use neither, it is loaded as d3-force asks | 3.0.1 | ISC, Mike Bostock | `d3-quadtree.min.js`, `57e2ad12…48b0e` |
| `d3-timer/` | the animation frame that ticks the simulation | 3.0.1 | ISC, Mike Bostock | `d3-timer.min.js`, `911ceda3…c9b36` |

- Each folder holds the package's built browser file, `dist/<name>.min.js`, and its `LICENSE`, copied as they are: not one byte changed.
- d3-force 3.0.0 asks for each of the three others in the range `1 - 3`; the newest in it, 3.0.1, is the one here.
- `index.html` loads them by plain `<script>` tags, before the page's own scripts; nothing is fetched while the page runs. Their first line is the author's comment naming the project's site, a comment only.

## 3d-force-graph, for the drawing in 3D

`3d-force-graph/` holds 3d-force-graph 1.80.1 (Vasco Asturiano, MIT, published on npm on 2026-09-29): a force-directed graph drawn in 3D with three.js, its forces run by d3-force-3d. It replaces the four d3 folders above once the drawing is in 3D, since it carries its own force engine.

| File | What it is |
|---|---|
| `3d-force-graph.min.js` | the package's browser build, `dist/3d-force-graph.min.js`, which defines `ForceGraph3D`; SHA-256 `13088340…23be9` |
| `LICENSE` | its licence, MIT |
| `bundled/<package>/LICENSE` | the licence of each package the build carries inside it, 31 of them, below |

The build carries these packages inside, as its source map lists them; the versions are those npm resolves for 3d-force-graph 1.80.1 as of its publication, and three's matches the build's own `REVISION`, 186.

| Role in the build | Packages, version | Licence |
|---|---|---|
| drawing in 3D | three 0.186.1, three-render-objects 1.43.0, three-forcegraph 1.43.5 | MIT |
| the forces, and their spatial indexes | d3-force-3d 3.0.6, d3-octree 1.1.0, d3-binarytree 1.0.2, d3-quadtree 3.0.1, d3-dispatch 3.0.1, d3-timer 3.0.1 | MIT, ISC for d3-quadtree, d3-dispatch, d3-timer |
| the other force engine, not used here | ngraph.forcelayout 3.3.1, ngraph.graph 20.1.2, ngraph.events 1.4.0, ngraph.random 1.2.0, ngraph.merge 1.0.0 | BSD-3-Clause, MIT for ngraph.merge |
| colours and scales | d3-scale 4.0.2, d3-scale-chromatic 3.1.0, d3-array 3.2.4, internmap 2.0.3, tinycolor2 1.6.0, polished 4.3.1 | ISC for the three d3 and internmap, MIT |
| the hover tooltip and its style | float-tooltip 1.7.5, preact 10.29.8, d3-selection 3.0.0, style-inject 0.3.0 | MIT, ISC for d3-selection |
| the component's plumbing | kapsule 1.16.3, accessor-fn 1.5.3, data-bind-mapper 1.0.3, lodash-es 4.18.1, @babel/runtime 7.29.7 | MIT |
| camera transitions | @tweenjs/tween.js 25.0.0 | MIT |

- The build is one plain script: it works from the file, `file://`, as from the server. It fetches nothing by itself; its one `fetch` serves `jsonUrl`, which the page never sets.
- Its first line is the author's comment naming the project's site. It adds the tooltip's style to the page's `<head>` when it loads, as published.
- polished ships its licence as `LICENSE.md`, kept under that name. style-inject is not among 3d-force-graph's dependencies, as the build was bundled with it: its 0.3.0, the last published, gave the licence.

## Fetching them again

In an empty scratch folder, never in the repository, and without installing anything:

```bash
npm pack d3-force@3.0.0 d3-dispatch@3.0.1 d3-quadtree@3.0.1 d3-timer@3.0.1
for archive in *.tgz; do mkdir "${archive%.tgz}" && tar -xzf "$archive" -C "${archive%.tgz}"; done
```

Then copy each `<name>-<version>/package/dist/<name>.min.js` and its `package/LICENSE` into `third-party/<name>/`, and check the SHA-256 above with `sha256sum`.

For 3d-force-graph, in another scratch folder: `npm pack 3d-force-graph@1.80.1`, unpack it the same way, and copy `package/dist/3d-force-graph.min.js` and `package/LICENSE`. The bundled packages' licences come from the tree npm resolves, its scripts never run:

```bash
npm install --ignore-scripts --no-audit --no-fund --before=2026-09-29T23:00:00Z 3d-force-graph@1.80.1
npm pack style-inject@0.3.0
```

Copy each bundled package's `LICENSE` from `node_modules/<package>/` into `3d-force-graph/bundled/<package>/`, style-inject's from its archive, and delete the scratch folder.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
