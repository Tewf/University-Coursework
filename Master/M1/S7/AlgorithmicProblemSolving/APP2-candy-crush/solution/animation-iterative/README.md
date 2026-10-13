# APP2 candy crush — the iterative DP, step by step

Two films, one per version of the report. Each one plays the same iterative algorithm
on three sticks, one inner-loop step at a time: the pseudocode line being executed is
lit, the candidate last piece `A[j+1..i]` is framed on the stick, `dp[j]` is boxed in
the table, and `dp[i]` and `cut[i]` change only when the algorithm changes them. Then
`RecoverCuts` follows `cut[]` back from `N`. It draws the borders `0..N` as a graph,
one arc per recovered piece (solid when it is sold, dashed when it is discarded), and
marks each cut on the stick.

| File | Report | What differs |
|---|---|---|
| `media/iterative-final-report.mp4` | final report, Algorithms 1 and 2 | the test is read as `g(j, i)`; RecoverCuts is its own listing |
| `media/iterative-first-report.mp4` | first report, Algorithm 1 | a `P[i]` row; the test is read through Lemma 1, `P[i] - P[j] > 0` |

The sticks are `101` (sold whole, no cut), `1001` (a discarded `00` between two cuts)
and `1001100011001`, the reports' running example (10, cuts `[5, 8]`). Prefixes listed
in `SLOW` are played line by line; the rest run fast, but every step is still shown.

Manim CE 0.21. The algorithm is transcribed once, in [iterative_model.py](iterative_model.py).
Running that file checks it against brute force on every stick up to N = 11, against the
report's dp/cut table, and against both handout samples (9 and 13). The scenes only replay
its trace.

## Rendering

```bash
conda activate manim
./render.sh        # 1080p30 -> media/iterative-*.mp4
./render.sh ql     # 480p draft
```

## Layout

| File | Role |
|---|---|
| `iterative_model.py` | the loop and RecoverCuts, returning one record per step |
| `iterative_scenes.py` | `FinalReport` and `FirstReport`; the sticks and the slow prefixes |
| `render.sh` | both renders, copied to `media/` |
