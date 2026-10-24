# visualization/: the TSP tour viewer

A page that draws the tours the solver wrote over the instances it solved, one panel per instance.
It opens from the file, offline, in Chrome or Firefox: no server, no install, no network.

**Not part of the hand-in.** `handin/pack.sh` does not pack this folder, and nothing here is compiled.

## How to open

1. From the project root, build, then write the instance's graph file and a tour:
   `bash build-TSPsolver.sh`, then `./build/TSPgraph <instance>.tsp out/graphs/<name>.json`
   and `./build/TSPsolver <instance>.tsp out/tours/<name>.tour`.
2. Double-click `visualization/index.html`, or run `firefox visualization/index.html`.
3. In the bar at the top, pick one or more graph files at once; pick again later to add more.
4. In an instance's panel, pick the `.tour` the solver wrote for it, or paste a tour (below).

## What it reads

The page never reads a `.tsp`, and computes no distance of its own: every length is a sum of the graph file's weights.

| File | Written by | Read as |
|---|---|---|
| graph file, `.json` | `build/TSPgraph` | the name, n, the coordinates or `null`, whether they are geographic, the lower triangle of the weights; the contract is `solution/include/InstanceReaderWriter/GraphWriter.h` |
| `.tour` | `build/TSPsolver` | `TOUR_SECTION`: city numbers from 1, ended by `-1` or `EOF` |

## What it shows

One panel per instance, one screen tall; scrolling the page snaps from one panel to the next.
Inside a panel, side by side:

| Left | Right |
|---|---|
| the instance's name and facts, the legend of its tours, its tour inputs, its messages | the drawing, filling the panel's height, and the weight matrix beside it for a larger instance |

In each panel:

- the instance's name, its number of cities and what its coordinates are;
- the cities, which show their number from 1 under the pointer, and "No tour yet" until a tour is added;
- every tour added, a closed path in its own colour, a little transparent so shared edges stay readable, with a ring around its start city;
- a legend, one row per tour: its colour, its label (its file name, or "pasted 1", "pasted 2"), its length as `TSPsolver` prints it, and a remove button.

The colours come in turn from a palette in `viewer-settings.js`. Geographic coordinates come latitude first: the page draws the longitude across and the latitude up, so north is up.

## Every weight

| Instance | The weights are shown as |
|---|---|
| at most 15 cities, with coordinates | the whole graph under the tours: every edge faint, its weight at its middle, each city's number from 1 |
| more cities | a heat map of the n by n weights beside the drawing, light at 0, dark at the largest; pointing at it reads out row, column and weight |
| weights only, no coordinates | the heat map alone, and a sentence saying the drawing waits for the placement commit |

The weights are drawn above the tours, so the weight of a tour's edge stays readable. The limit of 15 is `wholeGraphMaxVertexCount` in `viewer-settings.js`.

## Pasting a tour

Each panel's paste box takes either form:

- the text of a `.tour` file, from `TOUR_SECTION` to `-1`: read exactly as the file would be, counted from 1;
- a plain list of city numbers, separated by spaces, commas or new lines; a `-1` ends it, as in a file.

The choice beside it says how a plain list counts:

| Choice | Matches |
|---|---|
| from 1, as in a `.tour` file (the default) | a `.tour` file, and what `Tour`'s `operator<<` prints |
| from 0, as `Tour` in the code | `Tour::order()`: `solution/include/DataStructures/Tour.h` numbers cities from 0, like `Graph` |

Every tour given is kept and drawn, files and pastes alike, until its remove button is pressed. The tour input takes several `.tour` files at once.

## What it refuses

A graph file that is not one, a `.tsp` for instance, is named in red in the bar and gets no panel.
A tour that does not belong to its panel's instance is named in red and not added; the other files picked with it still are. It is refused for:

- a `DIMENSION` other than the instance's;
- a city twice, a city missing, or a number out of range, the city counted as the tour counts.

## How to test

1. Build, from the project root: `bash build-TSPsolver.sh`.
2. Run the check: `node visualization/check-against-solver.js`.
   - For every `.tsp` under `solution/TSP-instances/`, at any depth, it writes the graph file into `out/graphs/` and the trivial tour into `out/tours/`.
   - It compares the length the solver prints with the one the page's code computes from those two files, and checks that the drawing gets one position per city.
   - It also checks the paste box on one tour, counted from 1 and from 0.
   - One line per instance, then a summary; the exit code is 0 only when everything matches.
3. Open `index.html`, pick graphs from `out/graphs/`, then in each panel its tour from `out/tours/`, under the same subfolder and name; or paste one.

`out/` is ignored by git. The check needs Node only, no package; without `build/TSPgraph` or `build/TSPsolver` it says so and stops.

## Not yet

- No placement yet for the five instances with weights only, `dantzig42` and `gr17` to `gr48`; no animation, no plots.

## The tree

Grouped by purpose: each folder has a README with one row per file.

```
visualization/
├── README.md                  this page: what the viewer does, how to open it, how to test it
├── index.html                 the page's structure: the bar, the panels' place, the templates
├── page.css                   the page's frame: type, the bar, the snapping from panel to panel
├── viewer.js                  the page's wiring: the colours, and the graph input that adds panels
├── viewer-settings.js         the tunables: colours, the tours' palette, the whole-graph limit, sizes
├── check-against-solver.js    the test: the page's lengths against the solver's, with Node
├── reading/                   the solver's files, turned into data
│   ├── README.md              the folder's role, one row per file
│   ├── graph-file-reader.js   a graph file turned into a checked graph
│   ├── graph-weights.js       the weight between two cities, and a tour's length
│   ├── tour-reader.js         a .tour file turned into positions, with its checks
│   ├── pasted-tour-reader.js  a pasted tour turned into positions, with the same checks
│   └── file-picking.js        the files picked in an input, read one by one
├── panel/                     one instance's panel
│   ├── README.md              the folder's role, one row per file
│   ├── instance-panel.js      builds a panel, wires its inputs, keeps it current
│   ├── tour-legend.js         the legend: colour, label, length, remove button
│   └── panel.css              the panel's two columns and its left one
└── drawing/                   what a panel shows on its right
    ├── README.md              the folder's role, one row per file
    ├── instance-drawing.js    the SVG: whole graph when small, tours, cities
    ├── weight-matrix.js       the weights as a heat map, with a readout
    └── drawing.css            the right column, the drawing, the matrix
```

The check sits at the top because it loads files from `reading/`, `drawing/` and the settings: this folder is their common ancestor.

## Rules for this folder

- Plain `<script src>` only. From a file, Chrome refuses modules and `fetch()`.
- No external address, and no `.cpp`: nothing here may join the solver's build.
- Tunables live in `viewer-settings.js` only.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
