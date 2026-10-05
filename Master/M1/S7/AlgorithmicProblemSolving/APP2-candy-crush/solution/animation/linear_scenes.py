"""Chapters 5 and 6, the two Theta(N) methods: the inner loop of Methods 2 and
3 replaced by a running maximum over heights of the walk, which moves by one
at each step, so the maximum is kept up to date in O(1).

The ladder of values stands beside the walk with row v at height v.

    manim -qh linear_scenes.py LinearPrefix LinearBellman"""

from manim import DOWN, LEFT, RIGHT, UP, Arrow, FadeIn, FadeOut, Scene, VGroup

from candy_model import NEG, linear_bellman, linear_prefix
from captions import Panel, open_chapter
from drawing import FAINT, GREEDY, INK, SOLD, VALID, ValueGrid, label, legend_box, show
from film import A, N, P, left_zone

LADDER_X = 1.3
CELL = 0.5
CHANGED = "#FFE0B2"


def layout():
    stick, walk = left_zone(size=0.5, top=2.45, zero_y=0.65, unit=CELL, left=-6.0)
    heights = list(range(walk.high, walk.low - 1, -1))
    return stick, walk, heights


def ladder(walk, heights, names):
    keys = [(v, name) for v in heights for name in names]
    grid = ValueGrid(keys, (LADDER_X, walk.level_y(heights[0]) + CELL / 2), CELL, heights, names)
    return grid


def ladder_values(grid, heights, names, tables, changed=()):
    cells = VGroup()
    for v in heights:
        for name, table in zip(names, tables):
            fill = CHANGED if (v, name) in changed else FAINT
            cells.add(grid.filled((v, name), show(table[v]), fill))
    return cells


def boxed(lines, center):
    text = VGroup(*[label(line, 0.24) for line in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
    text.move_to(center)
    return VGroup(legend_box(text.width + 0.4, text.height + 0.3, text.get_center()), text)


class LinearPrefix(Scene):
    def construct(self):
        open_chapter(self, 5, "Method 4: Method 2 in linear time, Θ(N)",
                     "Method 2 looks, for each i, for the best f(j) − j among cuts lower "
                     "than i. Keep that best per height instead.")
        panel = Panel(self)
        stick, walk, heights = layout()
        names = ["best", "Q"]
        grid = ladder(walk, heights, names)
        final, steps = linear_prefix(A)
        row_y = walk.level_y(walk.low) - 0.7
        f_grid = ValueGrid([("f", j) for j in range(N + 1)],
                           (stick.border_x(0) - stick.size / 2, row_y + stick.size / 2),
                           stick.size, ["f"], range(N + 1))
        f_name = label("f", 0.3, INK, "BOLD").next_to(f_grid.center(("f", 0)), LEFT, buff=0.45)
        rules = boxed(["best[v] = max f(j) − j over cuts j at height v",
                       "Q[v] = max of best[u] over u < v",
                       "f(i) = max( f(i−1), i + Q[P[i]] )",
                       "a step up:  Q[h+1] = max(Q[h], best[h])",
                       "a step down:  Q[h−1] is already right",
                       "O(1) per segment:  Θ(N)"], (4.75, 0.2, 0))

        best = {v: NEG for v in heights}
        Q = dict(best)
        best[0] = 0
        values = ladder_values(grid, heights, names, [best, Q])
        marker = walk.dot(0, GREEDY, 0.11)
        self.play(FadeIn(stick.segments()), FadeIn(walk.grid()), FadeIn(walk.steps()),
                  FadeIn(walk.dots()), FadeIn(grid.headers("height v", "")), FadeIn(values),
                  FadeIn(rules), FadeIn(f_grid.empty()), FadeIn(f_name),
                  FadeIn(f_grid.filled(("f", 0), "0")), FadeIn(marker),
                  panel.say("Row v of the ladder sits at height v of the walk. Cut 0 is at "
                            "height 0 with f(0) − 0 = 0, so best[0] = 0."))
        self.wait(2.5)

        h, f = 0, 0
        for step in steps:
            i, up = step.i, A[step.i] == 1
            changed, arrows = {(step.h, "best")}, VGroup()
            if up:
                changed.add((step.h, "Q"))
                arrows.add(Arrow(grid.center((h, "best")), grid.center((step.h, "Q")), buff=0.12,
                                 color=VALID, stroke_width=3, max_tip_length_to_length_ratio=0.2))
                move = (f"a 1, up to {step.h}: Q[{step.h}] = max(Q[{h}], best[{h}]) = "
                        f"{show(step.Q[step.h])}.")
            else:
                move = f"a 0, down to {step.h}: Q[{step.h}] is unchanged."
            new_values = ladder_values(grid, heights, names, [step.best, step.Q], changed)
            new_marker = walk.dot(i, GREEDY, 0.11)
            candidate = i + step.Q[step.h]
            took = "the block wins" if step.f > f else "skipping keeps it"
            self.play(FadeOut(values), FadeIn(new_values), FadeOut(marker), FadeIn(new_marker),
                      FadeIn(arrows), FadeIn(f_grid.filled(("f", i), str(step.f))),
                      panel.say(f"i = {i}, {move}\nf({i}) = max(f({i - 1}) = {f}, {i} + "
                                f"Q[{step.h}] = {show(candidate)}) = {step.f}: {took}. "
                                f"Then best[{step.h}] takes f({i}) − {i}."),
                      run_time=0.8)
            self.wait(1.7 if i <= 5 else 1.0)
            self.play(FadeOut(arrows), run_time=0.2)
            values, marker, h, f = new_values, new_marker, step.h, step.f

        self.play(panel.say(f"f({N}) = {final}, the same answer as Method 2, from {N} "
                            "constant-time steps.\nMemory: two arrays over the 2N + 1 "
                            "possible heights."))
        self.wait(4)


class LinearBellman(Scene):
    def construct(self):
        open_chapter(self, 6, "Method 5: Method 3 in linear time, Θ(N)",
                     "Every break in Method 3 lands in column c = 0. Keep only G(i) = V[i][0], "
                     "read right to left, best kept per height.")
        panel = Panel(self)
        stick, walk, heights = layout()
        names = ["best", "R"]
        grid = ladder(walk, heights, names)
        final, steps = linear_bellman(A)
        row_y = walk.level_y(walk.low) - 0.7
        g_grid = ValueGrid([("G", i) for i in range(1, N + 1)],
                           (stick.border_x(0), row_y + stick.size / 2),
                           stick.size, ["G"], range(1, N + 1))
        g_name = label("G", 0.3, INK, "BOLD").next_to(g_grid.center(("G", 1)), LEFT, buff=0.45)
        rules = boxed(["a block A[i..k−1] broken off at a 0 in k:",
                       "  sells when P[k−1] > P[i−1]",
                       "best[v] = max k + G(k+1) over break points at v",
                       "R[v] = max of best[u] over u > v",
                       "G(i) = max( G(i+1) if A[i] = 0,  −i + R[P[i−1]] )",
                       "a sentinel 0 after segment N ends the last block",
                       "O(1) per segment:  Θ(N)"], (4.75, 0.2, 0))

        empty = {v: NEG for v in heights}
        values = ladder_values(grid, heights, names, [empty, empty])
        marker = walk.dot(N, GREEDY, 0.11)
        self.play(FadeIn(stick.segments()), FadeIn(walk.grid()), FadeIn(walk.steps()),
                  FadeIn(walk.dots()), FadeIn(grid.headers("height v", "")), FadeIn(values),
                  FadeIn(rules), FadeIn(g_grid.empty()), FadeIn(g_name), FadeIn(marker),
                  panel.say("Mirror image of Method 4: walk from the right end, and look "
                            "for break points higher than the start of the block."))
        self.wait(2.5)

        g_next = 0  # G(N+1)
        for step in steps:
            i = step.i
            changed = set()
            if step.inserted:
                k, height, value = step.inserted
                changed.add((height, "best"))
                insert = f"break point k = {k} at height {height}, worth {value}"
            else:
                insert = f"segment {i + 1} is a 1: no break point"
            if step.h == P[i] - 1:
                changed.add((step.h, "R"))
            new_values = ladder_values(grid, heights, names, [step.best, step.R], changed)
            new_marker = walk.dot(i - 1, GREEDY, 0.11)
            self.play(FadeOut(values), FadeIn(new_values), FadeOut(marker), FadeIn(new_marker),
                      FadeIn(g_grid.filled(("G", i), str(step.G))),
                      panel.say(f"i = {i}: {insert}. Height now P[{i - 1}] = {step.h}.\n"
                                f"G({i}) = {step.G}: "
                                + (f"skip this 0 and keep G({i + 1})." if A[i] == 0 and step.G == g_next
                                   else f"open a block here, −{i} + R[{step.h}].")),
                      run_time=0.7)
            self.wait(1.3 if i >= N - 3 else 0.8)
            values, marker, g_next = new_values, new_marker, step.G

        self.play(panel.say(f"G(1) = {final}: Method 3's V[1][0], without the other "
                            f"{N * (N + 1) // 2 - N} cells of its table."))
        self.wait(3.5)
