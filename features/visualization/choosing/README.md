# choosing/: choosing a file, suggestions first, then local files

How a + chooses its files: suggested by the page's server when the page is served, the computer's own files otherwise.

| File | Role |
|---|---|
| `file-picking.js` | wires a + and its hidden file input: the suggestion box when served, the local files from a file; every file chosen handed on as text |
| `suggestion-box.js` | the box of a +: the files the server lists, by their path and in its order, filtered as one types, and last "browse local files" |
| `suggestion-box.css` | the box's look: a small list under its +, entries at least 24 px tall |

## What the suggestions are, and their order

| + | Suggests | First |
|---|---|---|
| the bar's, for instances | the `.json` files of `features/visualization/graphs/`, shown by their path | the most recently created: a graph translated again counts as new |
| a panel's, for tours | the `.tour` files under `out/tours/` and the copies in `features/visualization/tours/`, shown by their path | the most recently opened through the server, then the most recently written |

- A suggestion is loaded from the server, never from the local disk.
- "browse local files", always last, opens the computer's own files. Served, a tour taken from there is also copied by the server into `features/visualization/tours/`, so it is suggested next time.
- Typing filters the list: an entry stays when its path holds the typed text, whatever the case. Enter takes the first entry left.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
