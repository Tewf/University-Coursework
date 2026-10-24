# panel/: one instance's panel

One instance's panel, from its template to its tours, its legend, its entry in the open files and its look.

| File | Role |
|---|---|
| `instance-panel.js` | builds a panel from the template, marks a translated graph, wires its x and its tour inputs, keeps its tours, facts, message and drawing current |
| `tour-legend.js` | the legend: one row per tour, its colour, label, length and an x that removes it |
| `open-files.js` | the list of open files at the top: one entry per instance, never two, and the order the panels follow |
| `reordering.js` | moves an entry and its panel together: an entry or a panel's grab handle dragged, or Alt and an arrow key |
| `open-files.css` | the list's look: a row of entries under the bar, and the line of the latest news |
| `panel.css` | the panel's two columns, one screen tall, and the left one: title and its mark, facts, legend, inputs, message |

## What a panel shows

Every instance gets the same panel, whatever class held it in the solver: the graph file follows the `Graph` class, so the page does too.

- the instance's name; its storage and completeness ("CompleteMatrixGraph, complete"), its number of cities, what its coordinates are;
- the cities, which show their number from 1 under the pointer, and "No tour yet" until a tour is added;
- every tour added, a closed path in its own colour, a little transparent so shared edges stay readable, with a ring around its start city;
- a legend, one row per tour: its colour, its label (its file name, or "pasted 1", "pasted 2"), its length as `TSPsolver` prints it, and an x that removes it.

The colours come in turn from a palette in `viewer-settings.js`. Geographic coordinates come latitude first: the page draws the longitude across and the latitude up, so north is up.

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

## A tour refused

A tour that does not belong to its panel's instance is named in red and not added; the other files picked with it still are. It is refused for:

- a `DIMENSION` other than the instance's;
- a city twice, a city missing, or a number out of range, the city counted as the tour counts;
- two cities one after the other that the graph does not join: the message names both.

## The open files

- One entry per instance, by its name: a file chosen again, or a `.tsp` translated again, updates its entry and keeps its one panel, brought into view.
- Choosing an entry brings its panel into view; a panel closed with its x stays in the list as "closed", and choosing it opens the panel again, tours and moved cities kept.
- A file that opens no panel has its entry too, saying why: "not supported format", "not a graph file yet", "not translated".
- Every entry has its x, labelled "dismiss <name>": it takes the entry off the list and leaves its panel, which has its own x. Chosen again, the entry comes back with that same panel, never a second one.
- The line after the entries says the latest news in full: what was translated, and where its graph file is.
- The list and the panels share one order. Drag an entry along the list, or a panel by the grab handle before its name onto the list or another panel; with the keyboard, Alt and an arrow key move a focused entry or handle one place.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
