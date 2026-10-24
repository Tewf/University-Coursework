# visualization/: the TSP tour viewer

A page that draws a tour the solver wrote over the instance it solved.
It opens from the file, offline, in Chrome or Firefox: no server, no install, no network.

**Not part of the hand-in.** `handin/pack.sh` does not pack this folder, and nothing here is compiled.

## Opening it

1. Build and run the solver from the project root:
   `bash build-TSPsolver.sh`, then `./build/TSPsolver <instance>.tsp out/<name>.tour`.
2. Double-click `visualization/index.html`, or run `firefox visualization/index.html`.
3. Pick the `.tsp`: its cities are drawn alone.
4. Pick the `.tour` the solver wrote for it, or paste a tour (below).

## What it reads

| File | Part | Read as |
|---|---|---|
| `.tsp` | `NODE_COORD_SECTION` | `EUC_2D`, `GEO` or `ATT`, as the solver reads them |
| `.tsp` | `EDGE_WEIGHT_SECTION` | `LOWER_DIAG_ROW` weights as given |
| `.tsp` | `DISPLAY_DATA_SECTION` | after the weights: the positions to draw, as in `dantzig42` |
| `.tour` | `TOUR_SECTION` | city numbers from 1, ended by `-1` or `EOF` |

Cities are matched by line position, as the solver's reader does. A generated instance, numbered from 0, reads the same way.

## What it shows

- the instance's name, its number of cities and its weight type;
- the cities alone, until a tour is given; the length line then says "no tour yet";
- the closed tour over the cities; the start city is larger, and hovering a city shows its number;
- where the tour came from, a file or the paste box, and its length with the solver's own distances: the number `TSPsolver` prints.

`GEO` files list the latitude first. The page draws the longitude across, so a map is not mirrored.

## Pasting a tour

The box under the file inputs takes either form:

- the text of a `.tour` file, from `TOUR_SECTION` to `-1`: read exactly as the file would be, counted from 1;
- a plain list of city numbers, separated by spaces, commas or new lines; a `-1` ends it, as in a file.

The choice beside it says how a plain list counts:

| Choice | Matches |
|---|---|
| from 1, as in a `.tour` file (the default) | a `.tour` file, and what `Tour`'s `operator<<` prints |
| from 0, as `Tour` in the code | `Tour::order()`: `solution/include/DataStructures/Tour.h` numbers cities from 0, like `Graph` |

**The last tour given is the one drawn**, file or paste: pressing Draw replaces a picked file, and picking a file replaces a paste.

## What it refuses

A tour that does not belong to the instance, picked or pasted, is named in red and not drawn:

- a `DIMENSION` other than the instance's;
- a city twice, a city missing, or a number out of range.

The message names a city the way the tour counts it: from 0 for a list pasted as counted from 0.

## How to test

1. Build the solver, from the project root: `bash build-TSPsolver.sh`.
2. Run the check: `node visualization/check-against-solver.js`.
   - For every `.tsp` under `solution/TSP-instances/`, at any depth, it writes the trivial tour into `out/tours/` and compares the solver's length with the page's.
   - It also checks the paste box on one tour, counted from 1 and from 0.
   - One line per instance, then a summary; the exit code is 0 only when everything matches.
3. Open `index.html`, pick a `.tsp` from `solution/TSP-instances/` and its tour from `out/tours/`, under the same subfolder and name; or paste one.

`out/` is ignored by git. The check needs Node only, no package; without `build/TSPsolver` it says so and stops.

## Not yet

- `gr17`, `gr21`, `gr24` and `gr48` give distances only: their length is shown, their cities are not drawn. Placing them from the distances is the next step.
- No animation, no second tour, no plots.

## Files

| File | Role |
|---|---|
| `index.html` | the page's structure: two file inputs, a paste box, the facts, a message line, the drawing |
| `page.css` | the page's look: layout and type |
| `viewer-settings.js` | the tunables: colours by kind, the drawing's size, margins and strokes |
| `tsplib-distances.js` | distances between two cities and along a tour, ported from `solution/src/DistanceFunctions.cpp` |
| `tsplib-reader.js` | the text of a `.tsp` or `.tour` file turned into data, cities by position |
| `pasted-tour-reader.js` | a tour pasted by hand turned into positions, with the same checks as a file |
| `tour-drawing.js` | the cities, and a tour over them, drawn into the SVG |
| `viewer.js` | the wiring: file inputs and paste box to the readers, readers to facts, message and drawing |
| `check-against-solver.js` | the test: the page's length against the solver's, on every instance, with Node |

## Rules for this folder

- Plain `<script src>` only. From a file, Chrome refuses modules and `fetch()`.
- No external address, and no `.cpp`: nothing here may join the solver's build.
- Tunables live in `viewer-settings.js` only.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
