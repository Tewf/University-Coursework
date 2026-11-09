# drawing/: what a panel shows on its right

The right of a panel: the instance drawn in 3D with its tours, and its weights, on the drawing or in a matrix beside it.

| File | Role |
|---|---|
| `city-placement.js` | every graph's cities placed in 3D from its weights: classical MDS, three eigenvectors by power iteration; pr1002 in about a second |
| `instance-drawing.js` | the 3D drawing, the same for every graph, made with 3d-force-graph: the cities, the connections, every tour in its colour; its first view |
| `force-layout.js` | the springs from the weights that keep the distances while a city is dragged, run by the 3D build's engine: the drag, the release, the reset |
| `drawing-labels.js` | the labels over the scene, facing the viewer: each city's number, each connection's weight, each tour's start ring |
| `blender-navigation.js` | the camera moved as in Blender's viewport: the mouse orbits, pans and zooms, the numpad's views, framing, a city selected; framing first puts the cities' objects in place and gives the camera the drawing's shape, so a panel opened out of view is framed right |
| `axis-gizmo.js` | Blender's axis gizmo in a corner, turning with the camera; a click on an end looks from that side |
| `tour-styling.js` | how a tour reads over its graph: thick, on top, outlined, its direction in arrowheads, curved apart where tours share an edge, one standing out at a time |
| `weight-matrix.js` | the distance matrix: the weights as a heat map on a canvas, and the readout of the pair under the pointer |
| `drawing.css` | the right column's layout, the scene and its labels, the matrix |

## What it shows

| Part | Shown for |
|---|---|
| the cities, spheres placed in 3D from the weights (classical MDS), with a line saying the layout is not a map: the file holds no coordinates | every instance |
| the connections, every edge faint, fainter still while a tour is shown; a missing edge, `null` in the file, is not drawn | up to 60 cities |
| each edge's weight at its middle, over everything | up to 15 cities |
| each city's number from 1, facing the viewer; beyond, under the pointer | up to 100 cities |
| each tour, as below, and a ring in its colour around its start city | every instance |
| the distance matrix beside the drawing, under its title: white at 0 to cyan at the largest, grey for no edge; its caption says what a cell is, and the pointer reads row, column and distance, or "no edge" | every instance |

The three limits are `connectionsMaxVertexCount`, `weightLabelsMaxVertexCount` and `numbersMaxVertexCount` in `viewer-settings.js`.

**How a tour reads**, `tour-styling.js`:

| Part | What it does |
|---|---|
| a thick tube in the tour's colour | drawn on top, nothing in front hides it; the cities alone are drawn over it |
| a thin white outline around it | where two edges cross, the later one reads whole, the earlier cut by its outline |
| an arrowhead at each edge's middle | the tour's direction, from each city to the next in the file's order |
| a slight curve | only on an edge two or more shown tours share: each to its own side, so none hides another |
| the graph's edges | still drawn, under the tours and fainter while one is shown (1.23:1 instead of 1.41:1) |
| a legend entry hovered or focused | its tour stands out, drawn over the others, which fade towards white, their start rings too |

Drawn without depth, the tours are layered in a fixed order instead: each edge's outline then the edge, in the order of the tours and of their edges, the tour standing out over all. The sizes are `space` settings in `viewer-settings.js`, PROVISIONAL. To set that order the code reaches the objects the 3D build keeps for each link and city, by the names of the version vendored in `third-party/`.

**Why three dimensions.** Weights that are not plane distances, such as gr17's, fit better in 3D, and the camera can look from any side. Classical MDS keeps the plane's two axes and adds the third: on the instances of points in the plane it is flat, the same as in 2D. The placed distances against the weights, by `check-city-placement.js`:

| Instances | In 2D | In 3D |
|---|---|---|
| the ten of `coord/` | 0.9998 to 1.0000 | the same, to 4 decimals |
| dantzig42, gr17, gr48 | 0.9967, 0.9923, 0.9880 | 0.9972, 0.9930, 0.9918 |
| gr21, gr24 | 0.9943, 0.9638 | 0.9936, 0.9577 |

The third axis lowers gr21 and gr24 a little: classical MDS fits the weights' inner products, not the distances themselves. numpy's full eigendecomposition gives the same four figures; the springs then refine the layout once a city is dragged.

**Moving a city**, as in Obsidian's graph view: press a city and drag it, in the plane facing you, and the others follow, pulled by springs that keep their distances; the edges, weights, numbers and tours follow every frame, the matrix does not. Let go, and the new shape stays: the springs settle it, nothing pulls it back, so a drag deforms the graph while the distances hold. "reset layout" puts every city back at once and the view as it began. It changes the display only, never a weight.

**Moving the view**, as in Blender's viewport, said again for the user in the page's guide, which the "?" in the drawing's corner opens at that part:

| To | Mouse | Touchpad, Blender's "emulate 3 button mouse" | Keys, the drawing focused |
|---|---|---|---|
| turn the view | middle drag; left drag on the background | Alt + left drag | |
| pan | Shift + middle drag; right drag | Shift + Alt + left drag | |
| zoom | the wheel; Ctrl + middle drag | a two-finger scroll or pinch | |
| look from the front, the right, the top | a click on the gizmo's -Y, X or Z end | | numpad 1, 3, 7; with Ctrl, the opposite side |
| switch perspective and orthographic | | | numpad 5 |
| frame every city, the selected one | | | Home, numpad . |

- A click selects a city, drawn orange, as Blender marks a selection; a click on the background selects none.
- Blender's views keep its Z up: the scene's y is Blender's Z, and its -z Blender's Y, so the front view shows the plane's two axes, as the 2D drawing did.
- The digits above the letters stand for the numpad, as Blender's "emulate numpad". A browser may keep Ctrl and a digit for its tabs; the gizmo's ends give the opposite sides too.
- Orthographic is approached by a field of view of 1 degree from far away, at the same size: the 3D build has only a perspective camera.

## The springs

`force-layout.js`, on the engine 3d-force-graph carries, d3-force-3d: Kamada and Kawai's springs, started from the classical MDS placement as stress majorization starts. The engine's own charge and centre forces are off; its link force, renamed, pulls on the springs alone, never on a drawn tour; until a city is dragged, the engine is frozen at the placement.

| Part | What it does |
|---|---|
| a spring along every edge | up to 150 cities; its rest length is the weight times the placement's own scale, `unitsPerWeight` |
| a spring to each city's 8 nearest by weight | always; alone beyond 150 cities, so pr1002 stays fluid; every link solved 8 times a tick |
| a city held | moved in the plane facing the camera (the 3D build's drag), the simulation at its hottest, alpha 1; nothing holds the others back, so they follow keeping their distances |
| a city let go | free again; the springs alone settle the new shape, the simulation cooling to a stop in about 5 s; nothing pulls the layout back |

`check-force-layout.js` drags the first city of gr17, berlin52 and dantzig42 half the drawing away in the real page, in headless Chrome: the others follow 92 to 99% of the way, and the edges' 3D lengths correlate with the weights at 0.997 or more, held and settled. Why these settings and not d3's own, measured in 2D on a 300 px drag held 2 s:

| Settings | Others followed | Correlation, held | Correlation, let go |
|---|---|---|---|
| d3's link force alone, alpha 0.3 | 6 to 40% | 0.976 to 0.984 | 0.996 to 1.000 |
| with the nearest springs, alpha 1 | 51 to 93% | 0.996 to 1.000 | 0.996 to 1.000 |

Every number is a `springs` or `space` setting in `viewer-settings.js`, PROVISIONAL.

**Frame times** were measured in headless Chrome, whose WebGL is software (SwiftShader), the page 1440 by 900, a tour shown and a city held, by the DevTools protocol's task time and the page's own frames. The main thread spends 5.9 ms a frame on berlin52 and 9.3 ms on pr1002, the springs, labels, gizmo and tour layering included. The software rasteriser then holds frames to 33 ms and 117 ms. A graphics card draws the same scenes well within a frame, not measured here.

The 3D build draws each panel in a WebGL context of its own, paused while the panel is out of view; Chrome keeps about sixteen at once, so past that many open panels the oldest is lost.

Generated with Claude Code (Anthropic) on 2026-10-24 and 2026-11-09. DALIA D4, an extra beyond the subject, see the report.
