# panel/: one instance's panel

One instance's panel, from its template to its tours, its legend, its entry in the open files and its look.

| File | Role |
|---|---|
| `instance-panel.js` | builds a panel from the template, marks a translated graph, wires its x and its tour inputs, keeps its tours, facts, message and drawing current |
| `tour-legend.js` | the legend: one entry per tour, its colour, short name and length, and an x that removes it |
| `method-list.js` | the list of the solver's methods under the facts, every one at once: one row per method the server lists, in its order |
| `method-list.css` | the list's look: its rows as entries, a row that cannot run greyed; a row's solve, and the notices |
| `solving.js` | a solve from the page: a row's "solve" asks where the tour goes, prefilled with the recommended file, `out/tours/<folder>/<instance>-<method>.tour`; the server runs the solver, a notice says so, and the tour joins the panel once written. Also the line under "Tours" that names that place and name |
| `open-files.js` | the list of open files at the top: one entry per instance, never two, and the order the panels follow |
| `reordering.js` | moves an entry and its panel together: an entry or a panel's grab handle dragged, or Alt and an arrow key |
| `open-files.css` | the list's look: a row of entries under the bar, and the line of the latest news |
| `panel.css` | the panel's two columns, one screen tall, and the left one: title and its mark, facts, tours, paste box, message |

## What a panel shows

Every instance gets the same panel, whatever class held it in the solver: the graph file follows the `Graph` class, so the page does too.

- the instance's name; its storage and completeness ("CompleteMatrixGraph, complete") and its number of cities; how the cities are placed and dragged is [drawing/](../drawing/README.md);
- the solver's methods, a list (below);
- the tours: one row, "Tours" and its +, then the recommended place and name of its tours, the default of a solve. Under them one entry per tour, or "No tour yet", then "paste a tour", folded until opened;
- every tour added, drawn in its own colour; the drawing's own rules are in [drawing/](../drawing/README.md).

Each tour's entry looks like an instance's in the open files, one look for one thing: a rounded frame at least 28 px tall, the highlight under the pointer, the cyan focus ring, its x after it. Inside:

| Part | What it is |
|---|---|
| a round chip, 12 px | the tour's colour, as drawn |
| its short name, in bold | the file's name without its folders and without `.tour`, "berlin52-trivial", whose method tells two methods' tours apart; "pasted 1", "pasted 2" for a pasted one; two of the same name get their folder in brackets, "berlin52-trivial (coord)", or their rank where the folder does not tell them apart |
| its length | as `TSPsolver` prints it, right-aligned in figures of one width |

The full name, a path when the server suggested the file, is in the entry's tooltip and in what a screen reader says, with the length. Hovering or focusing an entry singles out its tour in the drawing ([drawing/](../drawing/README.md), the legend row).

The colours come in turn from a palette in `viewer-settings.js`.

## The methods

Under the facts sits the list of the solver's methods, every one at once, as the solver's own table orders them: the server runs `build/TSPmethods <cities>` and the page keeps no list of its own. Each row looks like an entry in the tours and the open files.

| In a row | What it says |
|---|---|
| the name, and "suggested" or why it cannot run | suggested when the method is written and fits this machine; otherwise "not written yet", "too large: up to N cities", or both, the row greyed and without "solve" |
| time and memory | as formulas in n |
| here | the time it would take on this instance, in hours, minutes and seconds, "about 1 min 19 s", "under 1 s", past 100 000 hours "about 2.9 × 10⁶ h"; then the bytes its tables take, "920 PB" |
| its tooltip | the method's idea, one line from its header; then its steps here and the time of one |

A row that can run has its own "solve": it opens a small field under the row for where the tour goes, prefilled with the folder `out/tours/<subfolder>/`, the instance's own under `solution/TSP-instances/`, or `out/tours/other/`, so that `TSPsolver` names the file itself, `berlin52-trivial.tour`. A file path typed there is kept. "run", or Enter, starts it: a notice "solving berlin52 with trivial", with its x, while the solver runs; then the tour joins the panel as any tour does, and the notice says "written to out/tours/coord/berlin52-trivial.tour". A refusal or a failure is said in its place, in red, in the solver's own words, or as the server's time limit. Tab goes from one "solve" to the next.

The time and N come from TSPmethods, as everything else in a row. The time is an estimate: the formula's count of steps for this instance times one step timed on this machine, the same stand-in for every method, so that one not yet written gets a time; `solution/include/SolvingMethods/MethodDescriptions.h` says what a step does. N is the solver's own limit; held-karp fits up to 27 cities on this machine. Opened from the file, the page has no server to ask: the list says so, with the command lines that list the methods and solve by hand.

## Pasting a tour

"paste a tour" opens the paste box, its counting choice and its button; closed at first, it leaves the column to the tours. The box takes either form:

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

Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
