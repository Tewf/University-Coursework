# drawing/: what a panel shows on its right

The right of a panel: the instance drawn with its tours, and its weights, on the drawing or in a matrix beside it.

| File | Role |
|---|---|
| `city-placement.js` | every graph's cities placed from its weights: classical MDS, two eigenvectors by power iteration; pr1002 in about half a second |
| `instance-drawing.js` | the SVG drawing, the same for every graph: its connections and their weights, every tour in its colour, the cities and their numbers |
| `drawing-navigation.js` | a city dragged by hand, the drawing panned and zoomed, kept for the page's life: display only |
| `weight-matrix.js` | the weights as a heat map on a canvas, and the readout of the pair under the pointer |
| `drawing.css` | the right column's layout, the drawing's strokes and labels, the matrix |

## What it shows

| Part | Shown for |
|---|---|
| the cities, placed from the weights (classical MDS), with a line saying the layout is not a map: the file holds no coordinates | every instance |
| the connections, every edge faint; a missing edge, `null` in the file, is not drawn | up to 60 cities |
| each edge's weight at its middle, above the tours so a tour edge's weight stays readable | up to 15 cities |
| each city's number from 1; beyond, under the pointer | up to 100 cities |
| the matrix beside the drawing: white at 0 to cyan at the largest, grey for no edge; the pointer reads row, column and weight, or "no edge" | every instance |

The three limits are `connectionsMaxVertexCount`, `weightLabelsMaxVertexCount` and `numbersMaxVertexCount` in `viewer-settings.js`.

**Moving the drawing**, as in a graph view: press a city and drag it anywhere, its edges, weights and tours follow; drag the background to pan; the wheel zooms around the pointer; "reset layout" puts every city back. It changes the display only, never a weight, and lasts as long as the page, a closed panel included.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
