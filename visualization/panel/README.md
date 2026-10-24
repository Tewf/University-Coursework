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

## The open files

- One entry per instance, by its name: a file chosen again, or a `.tsp` translated again, updates its entry and keeps its one panel, brought into view.
- Choosing an entry brings its panel into view; a panel closed with its x stays in the list as "closed", and choosing it opens the panel again, tours and moved cities kept.
- A file that opens no panel has its entry too, saying why: "not supported format", "not a graph file yet", "not translated".
- The line after the entries says the latest news in full: what was translated, and where its graph file is.
- The list and the panels share one order. Drag an entry along the list, or a panel by the grab handle before its name onto the list or another panel; with the keyboard, Alt and an arrow key move a focused entry or handle one place.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
