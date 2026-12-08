# APP1 maze — the animation

Two and a half minutes in five chapters, following the report's order: the
binary tree of divisions built node by node with what each node stores, that
tree walked to find the route beside what the walk looks like on the maze, the
same maze filled in as a graph, A* on that graph, and both solvers running
side by side. A clock in the corner gives film time; the chapters are marks a
player can jump to.

| Start | Chapter | What it shows |
|---|---|---|
| 00:00 | The binary approach: generation | each `Divide` call draws a wall, opens a door, and adds one node; the panel spells out the node's record: region, t, j, i, children |
| 00:35 | The binary approach: solving | `Route` on the tree and on the maze at once: nodes entered, halves discarded, doors fixed, corridors read in one step |
| 01:21 | The maze as a graph | the same divisions filling the graph: one vertex per cell, one edge per door, n - 1 edges |
| 01:46 | A* on the graph | vertices settled in order of g + h, the panel giving g, h and f at each step |
| 02:10 | Both, side by side | one A* cell against one tree event per step, ending on the same route with both counts |

Manim CE 0.21 in the `manim` conda env. Nothing is placed by hand: the walls
appear in the order `Divide` drew them, the cells light up in the order A*
settled them, the tree is walked as `Route` walked it. The algorithms are the
report's pseudocode, transcribed in [maze_model.py](maze_model.py).

## Rendering it

```bash
conda activate manim
./render.sh        # 1080p60, about five minutes -> media/maze-generation-and-solving.mp4
./render.sh ql     # a 480p draft in under a minute
```

The script renders the five scenes, joins them, burns the clock in with
`ffmpeg drawtext`, writes the chapter marks, and prints the table above.
`media/` is gitignored.

The course page plays a committed web copy, `maze-generation-and-solving.mp4` beside this README, with
`maze-generation-and-solving.jpg` as its poster: the 720p30 render (`./render.sh qm`) re-encoded so it loads on a
phone, its chapter marks kept:

```bash
ffmpeg -i media/maze-generation-and-solving.mp4 -map 0:v:0 -map_chapters 0 -c:v libx264 -preset slow \
  -tune animation -crf 28 -pix_fmt yuv420p -movflags +faststart -an maze-generation-and-solving.mp4
ffmpeg -ss 150 -i maze-generation-and-solving.mp4 -frames:v 1 -q:v 4 maze-generation-and-solving.jpg
```

## Layout

| File | Role |
|---|---|
| `maze_model.py` | the maze as data: generation with its node records, and the traces of both solvers |
| `drawing.py` | where a cell, a wall, a door, a vertex, an edge and a tree node go on the canvas; the report's palette |
| `captions.py` | chapter titles and the record panel at the bottom |
| `tree_scenes.py` | chapters 1 and 2, the binary approach |
| `graph_scenes.py` | chapters 3 and 4, the graph and A* |
| `comparison_scene.py` | chapter 5, both side by side |
| `render.sh` | the five renders, the join, the clock, the chapter marks |
| `maze-generation-and-solving.mp4`, `maze-generation-and-solving.jpg` | the web copy the course page plays, and its poster |

The maze shown is 9 by 6, seed 17: 7 divisions, 8 corridors, and a route of 41
steps through 42 of the 54 cells, so it is close to the report's worst case.
A* settles 50 cells; the tree enters 15 nodes. Change `SEED` at the top of the
scene files, together, for another maze.
