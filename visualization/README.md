# visualization/: the TSP tour viewer

A page that draws the tours the solver wrote over the instances it solved, one panel per instance.
It opens from the file, offline, in Chrome or Firefox; or from its own small server on this machine, which also translates a picked `.tsp` by itself.

**Not part of the hand-in.** `handin/pack.sh` does not pack this folder, and nothing here is compiled.

## How to open

1. From the project root: `bash build-TSPsolver.sh`, then `node visualization/check-against-solver.js`, which writes every instance's trivial tour into `out/tours/`.
2. Run `node visualization/solver-bridge/serve-page.js` and open the address it prints.
3. In the bar, press +: it suggests the graph files of this session, the latest first, filtered as you type; its last entry, "browse local files", picks `.tsp` or graph files from anywhere, several at once. A `.tsp` is translated by itself, its graph file lasting as long as the server. A panel's x takes it off the page.
4. A panel's + suggests the tours under `out/tours/` the same way, then the local files.
5. Without the server, double-click `index.html`: each + opens the local files at once. Translate a `.tsp` first by dropping it into `visualization/graphs/` and running `node visualization/solver-bridge/translate-to-graphs.js`.
6. Or paste a tour into a panel's box (below).

## What it reads

The page never reads a `.tsp`, and computes no distance of its own: every length is a sum of the graph file's weights.

| File | Written by | Read as |
|---|---|---|
| graph file, `.json` | `build/TSPgraph` | the name, n, the coordinates or `null`, whether they are geographic, the lower triangle of the weights; the contract is `solution/include/InstanceReaderWriter/GraphWriter.h` |
| `.tour` | `build/TSPsolver` | `TOUR_SECTION`: city numbers from 1, ended by `-1` or `EOF` |

A graph translated by `solver-bridge/translate-to-graphs.js` carries `"translatedFrom"`: its panel shows a small page-and-arrow mark beside the name, whose tooltip says "translated from <file> by TSPgraph".

## What it shows

One panel per instance, one screen tall; scrolling the page snaps from one panel to the next. Above them, the open files list each instance once: `panel/README.md` says how.
Inside a panel, side by side:

| Left | Right |
|---|---|
| the instance's name and facts, the legend of its tours, its tour inputs, its messages | the drawing, filling the panel's height, and the weight matrix beside it |

Every instance gets the same panel, whatever class held it in the solver: the graph file follows the `Graph` class, so the page does too.

- the instance's name; its storage and completeness ("CompleteMatrixGraph, complete"), its number of cities, what its coordinates are;
- the cities, which show their number from 1 under the pointer, and "No tour yet" until a tour is added;
- every tour added, a closed path in its own colour, a little transparent so shared edges stay readable, with a ring around its start city;
- a legend, one row per tour: its colour, its label (its file name, or "pasted 1", "pasted 2"), its length as `TSPsolver` prints it, and an x that removes it.

The colours come in turn from a palette in `viewer-settings.js`. Geographic coordinates come latitude first: the page draws the longitude across and the latitude up, so north is up.

## The drawing and the matrix

| Part | Shown for |
|---|---|
| the cities, from the file's coordinates, or placed from the weights (classical MDS) with a line saying the layout is not a map | every instance |
| the connections, every edge faint; a missing edge, `null` in the file, is not drawn | up to 60 cities |
| each edge's weight at its middle, above the tours so a tour edge's weight stays readable | up to 15 cities |
| each city's number from 1; beyond, under the pointer | up to 100 cities |
| the matrix beside the drawing: white at 0 to cyan at the largest, grey for no edge; the pointer reads row, column and weight, or "no edge" | every instance |

The three limits are `connectionsMaxVertexCount`, `weightLabelsMaxVertexCount` and `numbersMaxVertexCount` in `viewer-settings.js`.

**Moving the drawing**, as in a graph view: press a city and drag it anywhere, its edges, weights and tours follow; drag the background to pan; the wheel zooms around the pointer; "reset layout" puts every city back. It changes the display only, never a weight, and lasts as long as the page, a closed panel included.

## Pasting a tour

Each panel's paste box takes either form:

- the text of a `.tour` file, from `TOUR_SECTION` to `-1`: read exactly as the file would be, counted from 1;
- a plain list of city numbers, separated by spaces, commas or new lines; a `-1` ends it, as in a file.

The choice beside it says how a plain list counts:

| Choice | Matches |
|---|---|
| from 1, as in a `.tour` file (the default) | a `.tour` file, and what `Tour`'s `operator<<` prints |
| from 0, as `Tour` in the code | `Tour::order()`: `solution/include/DataStructures/Tour.h` numbers cities from 0, like `Graph` |

Every tour given is kept and drawn, files and pastes alike, until its x is pressed.

One look means one thing everywhere: + adds, x removes, each at least 24 px square (WCAG 2.5.8).

The colours are the university's: navy for text, orange as the accent, cyan as the second, read from its own colour logo and site, and defined once in `viewer-settings.js` with each contrast ratio. Navy text is 13.31:1 on white; orange (3.80:1) and cyan (3.67:1) carry only marks, lines, borders and button fills, never small text.

## What it refuses

A picked file that is not a graph file gets an entry in the open files instead of a panel, "not supported format" unless it is a `.tsp`:

| Page opened | A picked `.tsp` |
|---|---|
| from its server | "translating ... through TSPgraph", then "translated: the graph file is visualization/graphs/<name>.json", and its panel opens |
| from the file | how to translate it, or to open the page from its server instead |

A tour that does not belong to its panel's instance is named in red and not added; the other files picked with it still are. It is refused for:

- a `DIMENSION` other than the instance's;
- a city twice, a city missing, or a number out of range, the city counted as the tour counts;
- two cities one after the other that the graph does not join: the message names both.

## How to test

1. Build, from the project root: `bash build-TSPsolver.sh`.
2. Run the check: `node visualization/check-against-solver.js`.
   - For every `.tsp` under `solution/TSP-instances/`, at any depth, it translates the graph into a temporary folder of its own, removed when it ends, and writes the trivial tour into `out/tours/`.
   - It compares the length the solver prints with the one the page's code computes from those two files, and checks that the drawing gets one position per city and the graph says what it was translated from.
   - It also checks the paste box on one tour, counted from 1 and from 0.
   - One line per instance, then a summary; the exit code is 0 only when everything matches.
3. Run the placement check: `node visualization/check-city-placement.js`. Each instance, its coordinates taken away, is placed from its weights, and the placed distances must correlate with the weights at 0.9 or more.
4. Run the server's check: `node visualization/check-page-server.js`. It starts the server on a free port, tries what it must serve, translate and refuse, then stops it by SIGTERM, Ctrl+C and a kill, and checks that its graph files go and a file put there by hand stays.
5. Open the page from the server: + suggests the graphs and the tours, or pick `.tsp` files and tours locally; or paste a tour.

`out/` and the graphs are ignored by git. The scripts need Node only, no package; without `build/TSPgraph` or `build/TSPsolver` they say so and stop.

## Not yet

- No animation, no plots.

## The tree

Grouped by purpose: each folder has a README with one row per file.

```
visualization/
├── README.md                  this page: what the viewer does, how to open it, how to test it
├── index.html                 the page's structure: the bar, the panels' place, the templates
├── page.css                   the page's frame: type, the bar, the snapping from panel to panel
├── viewer.js                  the page's wiring: the colours, and the bar's + whose files open in the list
├── opening-files.js           each instance file chosen opened in its entry: a graph, or a .tsp translated first
├── page-scripts.js            loads the page's scripts into Node, for the checks and the server
├── check-against-solver.js    the test: the page's lengths against the solver's, on every instance
├── check-page-server.js       the test: what the server serves, translates and refuses
├── check-city-placement.js    the test: placed cities' distances against the weights, on every instance
├── viewer-settings.js         the tunables: the university's palette, the tours' colours, the drawing's limits and sizes
├── reading/                   the solver's files, turned into data
│   ├── README.md              the folder's role, one row per file
│   ├── graph-file-reader.js   a graph file turned into a checked graph
│   ├── graph-weights.js       the weight between two cities, and a tour's length
│   ├── tour-reader.js         a .tour file turned into positions, with its checks
│   ├── pasted-tour-reader.js  a pasted tour turned into positions, with the same checks
│   └── translation-request.js asks the page's server to translate a .tsp, when served
├── panel/                     one instance's panel
│   ├── README.md              the folder's role, one row per file
│   ├── instance-panel.js      builds a panel, wires its inputs, keeps it current
│   ├── tour-legend.js         the legend: colour, label, length, and an x per tour
│   ├── open-files.js          the open files at the top: one entry per instance, the panels' order
│   ├── reordering.js          an entry and its panel moved together: dragged, or Alt and an arrow key
│   ├── open-files.css         the list's look: a row of entries under the bar, and the latest news
│   └── panel.css              the panel's two columns and its left one
├── choosing/                  choosing a file: suggestions first, then local files
│   ├── README.md              the folder's role, one row per file
│   ├── file-picking.js        a + and its input: the suggestion box when served, the local files otherwise
│   ├── suggestion-box.js      the box: listed files, the latest first, filtered, then "browse local files"
│   ├── opened-history.js      what this browser opened, and when, to rank the suggestions
│   └── suggestion-box.css     the box's look
├── drawing/                   what a panel shows on its right
│   ├── README.md              the folder's role, one row per file
│   ├── city-placement.js      cities without coordinates placed from the weights (classical MDS)
│   ├── instance-drawing.js    the SVG, the same for every graph: connections, tours, cities, numbers
│   ├── drawing-navigation.js  cities dragged by hand, the drawing panned and zoomed
│   ├── weight-matrix.js       the weights as a heat map, with a readout
│   └── drawing.css            the right column, the drawing, the matrix
├── graphs/                    the graph files: data only, momentary, ignored by git
│   ├── README.md              the folder's role, and why its files are momentary
│   └── .gitignore             tracks only these two files
└── solver-bridge/             the Node programs that run TSPgraph for the page
    ├── README.md              the folder's role, one row per file
    ├── translate-to-graphs.js a .tsp into a graph file, through TSPgraph: the one translation
    ├── serve-page.js          serves the page on 127.0.0.1, and translates a .tsp it is sent
    ├── file-listing.js        the graphs and tours the page may suggest, newest first, read-only
    └── session-files.js       the files a server session writes into graphs/, removed when it ends
```

**The graph files are momentary**: `graphs/` is empty at rest, and what the server wrote there goes when it ends; the reason, and who writes what, is in `graphs/README.md`.

Each Node file sits where its imports reach only down, or up to a folder that holds them: the checks and `page-scripts.js` at the top, since they use `reading/`, `drawing/` and `solver-bridge/`; `serve-page.js` needs only its neighbour and `../page-scripts.js`. No file imports from a sibling folder.

## Rules for this folder

- Plain `<script src>` only: from a file, Chrome refuses modules and `fetch()`. `fetch()` runs only when the page is served, to its own server: `/translate`, the two listings and the files they name.
- No address outside this machine: the only ones written here are the server's own, 127.0.0.1 and localhost. No `.cpp`: nothing here may join the solver's build.
- Tunables live in `viewer-settings.js` only.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
