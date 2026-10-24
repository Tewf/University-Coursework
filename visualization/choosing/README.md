# choosing/: choosing a file, suggestions first, then local files

How a + chooses its files: the latest suggested first when the page is served, the computer's own files otherwise.

| File | Role |
|---|---|
| `file-picking.js` | wires a + and its hidden file input: the suggestion box when served, the local files from a file; every file chosen handed on as text |
| `suggestion-box.js` | the box of a +: the files the server lists, the latest first, filtered as one types, and last "browse local files" |
| `opened-history.js` | remembers in this browser which files were opened and when, so the suggestions put them first |
| `suggestion-box.css` | the box's look: a small list under its +, entries at least 24 px tall |

"The latest" is what this browser opened most recently, then the newest file on the server. The history stays in this browser's storage, and nothing breaks when the browser refuses it.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
