# visualization/: the TSP tour viewer

A page that draws the tours the solver wrote over the instances it solved, one panel per instance.
It opens from the file, offline, in Chrome or Firefox; or from its own small server on this machine, which also translates a picked `.tsp` by itself.

**An extra, handed in.** The final archive holds this folder in `features/`, apart from `solution/`; nothing here is compiled, and the build does not read it.


In the hand-in archive, the provided instances are not under `solution/TSP-instances/`; the checks below need them back, as the archive's root `README.md` (`handin/archive-README.md` in the repository), says.

## How to open

1. From the project root: `bash build-TSPsolver.sh`.
2. Run `node features/visualization/solver-bridge/serve-page.js` and open the address it prints. A panel's methods solve its instance from the page, the tour written into `out/tours/`, named after the instance and the method: `out/tours/coord/berlin52-trivial.tour`.
3. In the bar, press +: it suggests the graph files by their path, filtered as you type; its last entry, "browse local files", picks `.tsp` or graph files from anywhere, several at once. A `.tsp` is translated by itself, its graph file lasting as long as the server. A panel's x takes it off the page.
4. A panel's + suggests the tours by their path the same way, then the local files; `choosing/README.md` gives the order.
5. Without the server, double-click `index.html`: each + opens the local files at once. Translate a `.tsp` first by dropping it into `features/visualization/graphs/` and running `node features/visualization/solver-bridge/translate-to-graphs.js`.
6. Or paste a tour into a panel's box (below).

## What it reads

The page never reads a `.tsp`, and computes no distance of its own: every length is a sum of the graph file's weights.

| File | Written by | Read as |
|---|---|---|
| graph file, `.json` | `build/TSPgraph` | the name, the storage, whether it is complete, n, and the lower triangle of the weights, `null` for a missing edge; no coordinates, since every graph is placed from its weights; the contract is `solution/include/InstanceReaderWriter/GraphWriter.h` |
| `.tour` | `build/TSPsolver` | `TOUR_SECTION`: city numbers from 1, ended by `-1` or `EOF` |

A graph translated by `solver-bridge/translate-to-graphs.js` carries `"translatedFrom"`: its panel shows a small page-and-arrow mark beside the name, whose tooltip says "translated from <file> by TSPgraph".

## What it shows

One panel per instance, one screen tall; scrolling the page snaps from one panel to the next. Above them, the open files list each instance once.
Inside a panel, side by side:

| Left | Right |
|---|---|
| the instance's name and facts, the legend of its tours, its tour inputs, its messages | the drawing, filling the panel's height, and the distance matrix beside it, under its title, its caption saying what a cell is |

Each part says how it works in its own folder's README:

| Part | Where it is told |
|---|---|
| the panel, its tours, the paste box, the open files and their order | `panel/README.md` |
| the drawing in 3D, the matrix, moving cities, moving the view as in Blender | `drawing/README.md` |
| the + buttons and their suggestions | `choosing/README.md` |
| the guide, for whoever opens the page: the bar's "Guide", the empty page's link and each drawing's "?" open it, each at its own part | `user-guide.js`; its text is in `index.html`, written once |

One look means one thing everywhere: + adds, x removes, each at least 24 px square (WCAG 2.5.8).

The colours are the university's: navy for text, orange as the accent, cyan as the second, read from its own colour logo and site, and defined once in `viewer-settings.js` with each contrast ratio. Navy text is 13.31:1 on white; orange (3.80:1) and cyan (3.67:1) carry only marks, lines, borders and button fills, never small text.

## What the instances + does with a file that is not a graph file

It gets an entry in the open files; anything but a `.tsp` or a `.tour` is "not supported format".

| File | Page served | Page opened from the file |
|---|---|---|
| a `.tsp` | "translating ... through TSPgraph", then "translated: the graph file is features/visualization/graphs/<name>.json", and its panel opens | how to translate it, or to open the page from its server instead |
| a `.tour` | added to the open panel of its instance: its NAME, else its file's name, each as it is, then without its method (`berlin52-trivial`, then `berlin52`), so tours named either way find it; with none open, the provided instance of that name, under `solution/TSP-instances/`, is translated, its panel opened, the tour in it | added to the open panel of its instance |
| a `.tour` whose instance is nowhere | "a tour of <name>: no instance of that name; open its graph or .tsp first" | the same |

## How to test

1. Build, from the project root: `bash build-TSPsolver.sh`.
2. Run the check: `node features/visualization/check-against-solver.js`.
   - For every `.tsp` under `solution/TSP-instances/`, at any depth, it translates the graph into a temporary folder of its own and has `TSPsolver` write the trivial tour into another, under the instance's subfolder, which the solver names `<instance>-trivial.tour`. Both are removed when it ends, so it leaves nothing in `graphs/` or `out/`.
   - It compares the length the solver prints with the one the page's code computes from those two files, and checks that the drawing gets one position per city and the graph says what it was translated from.
   - It also checks the paste box on one tour, counted from 1 and from 0.
   - One line per instance, then a summary. The exit code is 0 only when everything matches.
3. Run the placement check: `node features/visualization/check-city-placement.js`. Each instance is placed in 3D from its weights; the placed distances must correlate with the weights at 0.9 or more, each placement within 2 s. A second column gives the plane's correlation, for comparison.
4. Run the springs' check: `node features/visualization/check-force-layout.js`. It opens the page in a headless Chrome, and on gr17, berlin52 and dantzig42 drags the first city half the drawing away with the mouse, holds it, then lets go. The edges' 3D lengths must correlate with the weights at 0.9 or more, held and settled, and the page must throw nothing.
5. Run the server's check: `node features/visualization/check-page-server.js`. It starts the server on a free port and tries what it must serve, translate, list (the solver's methods), solve and refuse. Through the page's own code it checks that a page newer than its server is told so, and that a request the server does not know is said in words. Then it stops the server by SIGTERM, Ctrl+C and a kill, and checks that its graph files go and a file put there by hand stays. A second server, its time limit a millisecond, checks that a solve past it is stopped.
6. Run the first view's check: `node features/visualization/check-first-view.js`. It opens berlin52, gr17 and pr299 at once in a headless Chrome, at 1920x1080, 1440x900 and 1280x720, twice each. It brings each panel into view and requires every city on its canvas, the drawing filling at least half of it. A panel framed before its first frame used to open as an empty drawing, in up to a third of the runs.
7. Open the page from the server: + suggests the graphs and the tours, or pick `.tsp` files and tours locally; or paste a tour.

`out/` and the graphs are ignored by git. The scripts need Node only, no package, and the springs' check a Chrome or Chromium on the PATH, to run the page in; without `build/TSPgraph`, `build/TSPsolver` or the browser they say so and stop.

## Not yet

- No animation of the tours, no plots.

## The tree

Grouped by purpose: the files at the root, then one folder per purpose, each with a README that lists its files.

| File or folder | Role |
|---|---|
| `README.md` | this page: what the viewer does, how to open it, how to test it |
| `index.html` | the page's structure: the bar, the panels' place, the templates |
| `page.css` | the page's frame: type, the bar, the snapping from panel to panel |
| `viewer.js` | the page's wiring: the colours, the guide, and the bar's + whose files open in the list |
| `user-guide.js` | the guide, written once in index.html, opened at the part its button names |
| `user-guide.css` | the guide's look: its button in the bar, the dialog, a readable column |
| `opening-files.js` | each instance file chosen opened in its entry: a graph, or a .tsp translated first |
| `page-scripts.js` | loads the page's scripts into Node, for the checks and the server |
| `headless-chrome.js` | runs the page in a headless Chrome over its DevTools protocol, for the springs' check |
| `check-against-solver.js` | the test: the page's lengths against the solver's, on every instance |
| `check-page-server.js` | the test: what the server serves, translates and refuses |
| `check-city-placement.js` | the test: placed cities' distances against the weights, on every instance |
| `check-force-layout.js` | the test, in a browser: one city dragged far and let go, the 3D lengths against the weights |
| `check-first-view.js` | the test, in a browser: several instances opened at once, every city in each first view |
| `viewer-settings.js` | the tunables: the university's palette, the tours' colours, the drawing's limits and sizes |
| [`reading/`](reading/README.md) | the solver's files, turned into data; one row per file in its README |
| [`panel/`](panel/README.md) | one instance's panel; one row per file in its README |
| [`choosing/`](choosing/README.md) | choosing a file: suggestions first, then local files; one row per file in its README |
| [`drawing/`](drawing/README.md) | what a panel shows on its right; one row per file in its README |
| [`third-party/`](third-party/README.md) | other people's code, as published on npm; one row per file in its README |
| [`graphs/`](graphs/README.md) | the graph files: data only, momentary, ignored by git; one row per file in its README |
| [`tours/`](tours/README.md) | copies of the tours chosen from the local disk: momentary, ignored by git; one row per file in its README |
| [`solver-bridge/`](solver-bridge/README.md) | the Node programs that run TSPgraph for the page; one row per file in its README |


**The graph files and the tour copies are momentary**: `graphs/` and `tours/` are empty at rest, and what the server wrote there goes when it ends; the reason, and who writes what, is in `graphs/README.md` and `tours/README.md`.

Each Node file sits where its imports reach only down, or up to a folder that holds them: the checks and `page-scripts.js` at the top, since they use `reading/`, `drawing/` and `solver-bridge/`; `serve-page.js` needs only its neighbour and `../page-scripts.js`. No file imports from a sibling folder.

## Rules for this folder

- Plain `<script src>` only: from a file, Chrome refuses modules and `fetch()`. `fetch()` runs only when the page is served, to its own server, all in `reading/server-requests.js`.
- No address outside this machine is ever reached: the only ones the page's own code writes are the server's, 127.0.0.1 and localhost. The vendored files in `third-party/` name their project's site in a first-line comment, as published. No `.cpp`: nothing here may join the solver's build.
- Tunables live in `viewer-settings.js` only.

Generated with Claude Code (Anthropic) on 2026-10-24, 2026-11-02 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
