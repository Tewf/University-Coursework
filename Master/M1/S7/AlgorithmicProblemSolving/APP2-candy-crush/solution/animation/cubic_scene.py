"""Chapter 2, Method 1: the interval DP. F(l, r) is filled one length at a
time; a sub-stick sells whole, or splits at an unsold 0. Then Pieces reads
the sold blocks back from the split table.

    manim -qh cubic_scene.py IntervalDP"""

from manim import DOWN, LEFT, RIGHT, UP, FadeIn, FadeOut, LaggedStart, Scene, VGroup

from candy_model import interval_dp, operation_counts
from captions import Panel, open_chapter
from drawing import FAINT, GREEDY, LIME, SOLD, ValueGrid, label, legend_box
from film import A, N, P, STICK, left_zone

WHOLE = "#D6E4F0"  # a sub-stick that sells as one block
ZERO = "#F5F5F5"


def recurrence():
    lines = ["if P[r] > P[l−1]:   F(l, r) = r − l + 1   (sells whole)",
             "otherwise:   F(l, r) = max of F(l, k−1) + F(k+1, r)",
             "over the 0s k in l..r   (split where a 0 stays unsold)",
             "answer F(1, N).   N²/2 cells × up to N splits:  Θ(N³)"]
    text = VGroup(*[label(line, 0.25) for line in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    return VGroup(legend_box(text.width + 0.4, text.height + 0.3, text.get_center()), text)


class IntervalDP(Scene):
    def construct(self):
        open_chapter(self, 2, "Method 1: interval DP, Θ(N³)",
                     "Solve every sub-stick A[l..r], shortest first. "
                     "It sells whole, or some 0 inside stays unsold and splits it in two.")
        panel = Panel(self)
        stick, walk = left_zone()
        trace = interval_dp(A)
        grid = ValueGrid(trace.F.keys(), (1.1, 2.3), 0.34, range(1, N + 1), range(1, N + 1))
        formula = recurrence().move_to([-3.5, -1.55, 0])

        self.play(FadeIn(stick.segments()), FadeIn(stick.indices()), FadeIn(walk.grid()),
                  FadeIn(walk.steps()), FadeIn(walk.dots()), FadeIn(grid.empty()),
                  FadeIn(grid.headers("l", "r")), FadeIn(formula),
                  panel.say("The table holds F(l, r): the most that can be sold from "
                            "A[l..r] alone. Row l, column r; only r ≥ l exists."))
        self.wait(2)

        explain = {1: "Length 1: a lone 1 sells (1), a lone 0 does not (0).",
                   2: "Length 2: 11 sells whole; 10 and 01 split at their 0 and keep the 1.",
                   3: "Length 3: blue cells sell whole (P[r] > P[l−1]); "
                      "the others take the best split at a 0."}
        for length in range(1, N + 1):
            keys = [(l, l + length - 1) for l in range(1, N - length + 2)]
            cells = []
            for key in keys:
                whole = trace.split[key] == "whole"
                fill = WHOLE if whole else (FAINT if trace.F[key] else ZERO)
                cells.append(grid.filled(key, str(trace.F[key]), fill))
            words = explain.get(length, f"Length {length}: {len(keys)} sub-stick"
                                f"{'s' if len(keys) > 1 else ''}, each trying every 0 "
                                "inside it as the split.")
            pace = 1.0 if length <= 3 else 0.45
            self.play(LaggedStart(*[FadeIn(cell) for cell in cells], lag_ratio=0.15),
                      panel.say(words) if length <= 4 or length == N else
                      panel.say(words), run_time=pace)
            self.wait(1.6 if length <= 3 else 0.25)

        # Pieces: follow the split table down from (1, N).
        marks, sold = VGroup(), VGroup()
        stack = [(1, N)]
        while stack:
            l, r = stack.pop(0)
            if l > r or trace.split[(l, r)] is None:
                continue
            cell = grid.highlight((l, r))
            if trace.split[(l, r)] == "whole":
                block = stick.bracket(l, r, SOLD, text=str(r - l + 1))
                sold.add(block)
                self.play(FadeIn(cell), FadeIn(block), panel.say(
                    f"F({l}, {r}) = {trace.F[(l, r)]}: A[{l}..{r}] = {STICK[l - 1:r]} "
                    f"sells whole, P[{r}] = {P[r]} > P[{l - 1}] = {P[l - 1]}."))
            else:
                k = trace.split[(l, r)]
                zero = VGroup(stick.dim(k), stick.frame(k, k, LIME, 3))
                left_value = trace.F.get((l, k - 1), 0)
                right_value = trace.F.get((k + 1, r), 0)
                self.play(FadeIn(cell), FadeIn(zero), panel.say(
                    f"F({l}, {r}) = {trace.F[(l, r)]}: not sellable whole, best split at the "
                    f"0 in position k = {k},\nF({l}, {k - 1}) + F({k + 1}, {r}) = "
                    f"{left_value} + {right_value}."))
                stack[:0] = [(l, k - 1), (k + 1, r)]
            marks.add(cell)
            self.wait(1.8)

        counts = operation_counts(200)["Method 1"]
        self.play(panel.say(
            f"Sold: {' and '.join(STICK[l - 1:r] for l, r in trace.pieces)}, total "
            f"{trace.F[(1, N)]}. Exact, but slow: {trace.operations} steps here,\n"
            f"{counts:,} on a stick of 200 (the worst shape). Θ(N³) time, Θ(N²) memory."))
        self.wait(4)
