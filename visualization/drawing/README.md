# drawing/: what a panel shows on its right

The right of a panel: the instance drawn with its tours, and its weights, on the drawing or in a matrix beside it.

| File | Role |
|---|---|
| `city-placement.js` | the cities of a graph without coordinates placed from its weights: classical MDS, two eigenvectors by power iteration |
| `instance-drawing.js` | the SVG drawing, the same for every graph: its connections and their weights, every tour in its colour, the cities and their numbers |
| `drawing-navigation.js` | a city dragged by hand, the drawing panned and zoomed, kept for the page's life: display only |
| `weight-matrix.js` | the weights as a heat map on a canvas, and the readout of the pair under the pointer |
| `drawing.css` | the right column's layout, the drawing's strokes and labels, the matrix |

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4; not part of the hand-in, see README.
