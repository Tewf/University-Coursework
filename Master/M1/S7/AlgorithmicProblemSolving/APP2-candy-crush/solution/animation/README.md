# APP2 candy crush — the animation

About four minutes in seven chapters, following the report's order: the stick
and the prefix walk that turns "does this piece sell" into one comparison, then
each of the five exact methods run on the same stick, then all five side by
side. A corner clock gives film time, and a player can jump to each chapter's
mark.

| Start | Chapter | What it shows |
|---|---|---|
| 00:00 | The stick, and its walk | the stick as a ±1 walk P; a piece sells iff the walk ends higher than it started; greedy sells 9, the optimum 10 |
| 00:27 | Method 1: interval DP | the F(l, r) triangle filled one length at a time, then `Pieces` following the splits down from F(1, N) |
| 01:05 | Method 2: the last sold block | for each i, arcs from every lower cut j on the walk, the best one kept; f(j) sits under cut j |
| 01:48 | Method 3: a Bellman counter | the V[i][c] table filled from the end of the stick back, then the take/break path from V[1][0] |
| 02:31 | Method 4: Method 2 in linear time | a best/Q ladder beside the walk, row v at height v, updated in O(1) per step |
| 03:10 | Method 5: Method 3 in linear time | the same, mirrored: right to left, best break points above, G(i) under each segment |
| 03:41 | Five exact methods, one answer | all five answers recomputed, step counts at N = 13 and 200 on a log scale |

The stick is `1001100011001`, the report's counterexample to greedy: longest
piece first sells 9, every exact method 10. Change `STICK` in
[film.py](film.py) and every chapter follows.

Manim CE 0.21 in the `manim` conda env. Nothing is placed by hand: every cell
fills in the order its algorithm filled it, every arc and arrow is a choice the
algorithm made, every number is read off the run. The algorithms are the
report's pseudocode, transcribed in [candy_model.py](candy_model.py) and checked
there against brute force on every stick up to N = 11 and 300 random ones.

## Rendering it

```bash
conda activate manim
./render.sh        # 1080p60 -> media/candy-stick-five-methods.mp4
./render.sh ql     # a 480p draft
```

The script renders the seven scenes, joins them, burns the clock in with
`ffmpeg drawtext`, writes the chapter marks, and prints the table above.
`media/` is gitignored.

The course page plays a committed web copy, `candy-stick-five-methods.mp4` beside this README, with
`candy-stick-five-methods.jpg` as its poster: the 720p30 render (`./render.sh qm`) re-encoded so it loads on a
phone, its chapter marks kept:

```bash
ffmpeg -i media/candy-stick-five-methods.mp4 -map 0:v:0 -map_chapters 0 -c:v libx264 -preset slow \
  -tune animation -crf 28 -pix_fmt yuv420p -movflags +faststart -an candy-stick-five-methods.mp4
ffmpeg -ss 235 -i candy-stick-five-methods.mp4 -frames:v 1 -q:v 4 candy-stick-five-methods.jpg
```

## Layout

| File | Role |
|---|---|
| `candy_model.py` | the five methods, greedy and brute force, each returning its trace |
| `film.py` | the stick every chapter follows, and where it and its walk sit |
| `drawing.py` | where a segment, a walk point, a table cell go on the canvas; the palette |
| `captions.py` | chapter titles and the explanation panel at the bottom |
| `problem_scene.py` | chapter 1, the stick, the walk, greedy against the optimum |
| `cubic_scene.py` | chapter 2, Method 1 |
| `quadratic_scenes.py` | chapters 3 and 4, Methods 2 and 3 |
| `linear_scenes.py` | chapters 5 and 6, Methods 4 and 5 |
| `summary_scene.py` | chapter 7, all five side by side |
| `render.sh` | the seven renders, the join, the clock, the chapter marks |
| `candy-stick-five-methods.mp4`, `candy-stick-five-methods.jpg` | the web copy the course page plays, and its poster |
