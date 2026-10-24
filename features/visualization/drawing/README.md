# drawing/: what a panel shows on its right

The right of a panel: the instance drawn with its tours, and its weights, on the drawing or in a matrix beside it.

| File | Role |
|---|---|
| `city-placement.js` | every graph's cities placed from its weights: classical MDS, two eigenvectors by power iteration; pr1002 in about half a second |
| `instance-drawing.js` | the SVG drawing, the same for every graph: its connections and their weights, every tour in its colour, the cities and their numbers; drawn once, then moved in place each tick |
| `force-layout.js` | the springs from the weights that keep the distances while a city is dragged, d3-force ticking them: the drag, the release, the reset |
| `drawing-navigation.js` | the drawing panned and zoomed, kept for the page's life: display only |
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

**Moving the drawing**, as in Obsidian's graph view: press a city and drag it, and the others follow, pulled by springs that keep their distances; edges, weights, numbers and tours move with them every tick, the matrix does not. Let go, and the layout glides back to its placement. Drag the background to pan; the wheel zooms around the pointer; "reset layout" puts every city back at once, stops the springs, and puts the view at rest. It changes the display only, never a weight; the view lasts as long as the page, a closed panel included.

## The springs

`force-layout.js`, with d3-force 3.0.0 from `../third-party/`: Kamada and Kawai's springs, started from the classical MDS placement as stress majorization starts.

| Part | What it does |
|---|---|
| a spring along every edge | up to 150 cities; its rest length is the weight times the placement's own scale, `pixelsPerWeight` |
| a stiffer spring to each city's 8 nearest by weight | always, its links solved 8 times a tick; alone beyond 150 cities, so pr1002 stays fluid |
| a city held | pinned under the pointer, the simulation hot (alpha 1); nothing holds the others back, so they follow keeping their distances |
| a city let go | free again; every city pulled back towards its placed position, the simulation cooling to a stop in about 5 s |
| the first press | where the weights are not plane distances, the springs refine the placement a little: gr17's cities move up to 63 px |

Why more than d3's own settings, measured once in a scratch run, the first city dragged 300 px and held 2 s (`check-force-layout.js` drags it farther, a drawing's width):

| Settings | Others followed | Correlation, held | Correlation, let go |
|---|---|---|---|
| d3's link force alone, alpha 0.3 | 6 to 40% | 0.976 to 0.984 | 0.996 to 1.000 |
| with the stiffer nearest springs, alpha 1 | 51 to 93% | 0.996 to 1.000 | 0.996 to 1.000 |

On gr17, berlin52, dantzig42 and ch130; pr1002, joined only to its nearest, follows 8% and keeps 0.979 held. Every number is a `springs` setting in `viewer-settings.js`, PROVISIONAL. A tick moves the drawn elements instead of drawing them again: in headless Chrome, a tick and its move take 1.5 ms on berlin52 and 2.2 ms on pr1002, 60 frames a second, none dropped.

Generated with Claude Code (Anthropic) on 2026-10-24. DALIA D4, an extra beyond the subject, see the report.
