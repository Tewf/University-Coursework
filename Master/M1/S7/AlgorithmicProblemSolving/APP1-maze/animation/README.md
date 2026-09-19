# APP1 maze — the animation

A one-minute film in two scenes: recursive division building a $12\times8$
maze while its binary tree of divisions grows beside it, then the same maze
solved twice, A* settling cells on the left and the tree being descended on the
right, both ending on the same route.

Manim CE 0.21, in the `manim` conda env. Nothing is placed by hand: the walls
appear in the order `Divide` drew them, the cells light up in the order A*
settled them, the tree is walked as `Route` walked it. The algorithms are the
report's pseudocode, transcribed in [maze_model.py](maze_model.py).

## Rendering it

```bash
conda activate manim
manim -qh scenes.py Generation Solving        # media/videos/scenes/1080p60/*.mp4
```

`media/` is gitignored; the command above rebuilds it in under a minute. The
two scenes concatenate with `ffmpeg -f concat` into
`media/maze-generation-and-solving.mp4`.

## Layout

| File | Role |
|---|---|
| `maze_model.py` | the maze as data: generation, the tree, the traces of both solvers |
| `drawing.py` | where a cell, a wall, a door and a tree node go on the canvas; the report's palette |
| `scenes.py` | the two scenes, replaying those records |

The maze shown is seed 6: A* settles 87 of its 96 cells, the tree enters 27
nodes. Change `SEED` at the top of `scenes.py` for another.
