# third-party/: other people's code, as published

The code the page uses and did not write: d3-force and the three modules it needs, each as its author published it on npm. `drawing/force-layout.js` runs its springs on d3-force. These files are neither ours nor the AI's, so they carry no DALIA line; only this README is ours.

| Folder | What it is | Version | Licence | File, its SHA-256 |
|---|---|---|---|---|
| `d3-force/` | a force-directed layout: nodes moved by springs along links, ticked by a simulation | 3.0.0 | ISC, Mike Bostock | `d3-force.min.js`, `1e07b473…dff6b` |
| `d3-dispatch/` | the simulation's events, a tick or its end | 3.0.1 | ISC, Mike Bostock | `d3-dispatch.min.js`, `94b3bbdb…ba0af` |
| `d3-quadtree/` | the spatial index d3-force's collision and many-body forces use; the springs use neither, it is loaded as d3-force asks | 3.0.1 | ISC, Mike Bostock | `d3-quadtree.min.js`, `57e2ad12…48b0e` |
| `d3-timer/` | the animation frame that ticks the simulation | 3.0.1 | ISC, Mike Bostock | `d3-timer.min.js`, `911ceda3…c9b36` |

- Each folder holds the package's built browser file, `dist/<name>.min.js`, and its `LICENSE`, copied as they are: not one byte changed.
- d3-force 3.0.0 asks for each of the three others in the range `1 - 3`; the newest in it, 3.0.1, is the one here.
- `index.html` loads them by plain `<script>` tags, before the page's own scripts; nothing is fetched while the page runs. Their first line is the author's comment naming the project's site, a comment only.

## Fetching them again

In an empty scratch folder, never in the repository, and without installing anything:

```bash
npm pack d3-force@3.0.0 d3-dispatch@3.0.1 d3-quadtree@3.0.1 d3-timer@3.0.1
for archive in *.tgz; do mkdir "${archive%.tgz}" && tar -xzf "$archive" -C "${archive%.tgz}"; done
```

Then copy each `<name>-<version>/package/dist/<name>.min.js` and its `package/LICENSE` into `third-party/<name>/`, and check the SHA-256 above with `sha256sum`.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
