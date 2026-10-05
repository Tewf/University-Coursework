"""Chapters 3 and 4, the two Theta(N^2) methods: Method 2 asks where the last
sold block starts (arcs on the walk), Method 3 reads the stick left to right
with a counter (a 2D table, then the path through it).

    manim -qh quadratic_scenes.py PrefixDP BellmanCounter"""

from manim import (DOWN, LEFT, RIGHT, UP, Arrow, ArcBetweenPoints, Create, FadeIn,
                   FadeOut, LaggedStart, Scene, VGroup)

from candy_model import NEG, bellman_counter, prefix_dp
from captions import Panel, open_chapter
from drawing import (FAINT, GREEDY, INK, LIME, SOLD, VALID, ValueGrid, label,
                     legend_box, show)
from film import A, N, P, STICK, left_zone

BREAK = "#DCEDC8"
IMPOSSIBLE = "#F5F5F5"


def boxed(lines, size=0.26, center=(3.6, 0.6, 0)):
    text = VGroup(*[label(line, size) for line in lines]).arrange(DOWN, aligned_edge=LEFT, buff=0.13)
    text.move_to(center)
    return VGroup(legend_box(text.width + 0.4, text.height + 0.3, text.get_center()), text)


class PrefixDP(Scene):
    """f(i) for each prefix: skip segment i, or end a sold block A[j+1..i] at
    it, for every cut j lower on the walk than i."""

    def construct(self):
        open_chapter(self, 3, "Method 2: the last sold block, Θ(N²)",
                     "Solve the prefixes A[1..i]. Segment i is unsold, or it ends a "
                     "sold block A[j+1..i] that starts after a solved prefix.")
        panel = Panel(self)
        stick, walk = left_zone(size=0.5, top=2.45, zero_y=0.55, unit=0.45, left=-6.0)
        trace = prefix_dp(A)
        row_y = walk.level_y(walk.low) - 0.75
        f_grid = ValueGrid([("f", j) for j in range(N + 1)],
                           (stick.border_x(0) - stick.size / 2, row_y + stick.size / 2),
                           stick.size, ["f"], range(N + 1))
        formula = boxed(["f(0) = 0,   f(i) = the larger of",
                         "•  f(i−1)   (segment i unsold)",
                         "•  f(j) + (i − j)  for each j < i with P[j] < P[i]",
                         "    (the last sold block is A[j+1..i])",
                         "answer f(N).  N values × up to N cuts:  Θ(N²)"],
                        center=(3.75, 1.2, 0))
        f_name = label("f(j)", 0.3, INK, "BOLD").next_to(f_grid.center(("f", 0)), LEFT, buff=0.45)

        self.play(FadeIn(stick.segments()), FadeIn(walk.grid()), FadeIn(walk.steps()),
                  FadeIn(walk.dots()), FadeIn(f_grid.empty()), FadeIn(f_name), FadeIn(formula),
                  FadeIn(f_grid.filled(("f", 0), "0")),
                  panel.say("f(j) sits right under cut j of the walk. A block A[j+1..i] "
                            "sells when point i is higher than point j:\nthe candidates "
                            "for f(i) are the cuts to the left of i and below it."))
        self.wait(2.5)

        for i in range(1, N + 1):
            here = walk.dot(i, GREEDY, 0.11)
            arcs = VGroup()
            for j, value in trace.candidates[i]:
                chosen = j == trace.arg[i]
                arcs.add(ArcBetweenPoints(walk.point(j), walk.point(i), angle=-0.9,
                                          stroke_color=SOLD if chosen else VALID,
                                          stroke_width=5 if chosen else 1.8))
            cell = f_grid.filled(("f", i), str(trace.f[i]), "#D6E4F0" if trace.arg[i] is not None else FAINT)
            listed = ", ".join(f"{j}→{v}" for j, v in trace.candidates[i]) or "none"
            if trace.arg[i] is None:
                verdict = f"no block beats skipping, so f({i}) = f({i - 1}) = {trace.f[i]}"
            else:
                j = trace.arg[i]
                verdict = (f"best j = {j}: block A[{j + 1}..{i}] = {STICK[j:i]}, "
                           f"f({i}) = f({j}) + {i - j} = {trace.f[i]}")
            pace = 1.0 if i <= 5 else 0.6
            self.play(FadeIn(here), Create(arcs), panel.say(
                f"i = {i}, P[{i}] = {P[i]}.   Cuts below it, j → f(j) + {i} − j:  {listed}\n"
                f"{verdict}."), run_time=pace)
            self.play(FadeIn(cell), run_time=0.3)
            self.wait(1.7 if i <= 5 else 1.0)
            self.play(FadeOut(here), FadeOut(arcs), run_time=0.25)

        blocks = VGroup(*[stick.bracket(l, r, SOLD, text=str(r - l + 1)) for l, r in trace.pieces])
        self.play(FadeIn(blocks), panel.say(
            f"f({N}) = {trace.f[N]}. Following the chosen j back from i = {N} gives the blocks: "
            f"{' and '.join(STICK[l - 1:r] for l, r in trace.pieces)}.\n"
            f"{trace.operations} steps here: one pass over j for each i, N(N+1)/2 in all."))
        self.wait(4)


class BellmanCounter(Scene):
    """V[i][c]: the best still sellable from segment i on, with c segments
    open. Filled from the end of the stick back; then the path from V[1][0]."""

    def construct(self):
        open_chapter(self, 4, "Method 3: a Bellman counter, Θ(N²)",
                     "Read the stick left to right, carrying c, the length of the block "
                     "still open. Take the segment, or break on a 0.")
        panel = Panel(self)
        stick, _ = left_zone(size=0.46, top=2.45, left=-6.3)
        trace = bellman_counter(A)
        keys = [key for key in trace.V if key[1] <= max(key[0] - 1, 0) or key[0] == N + 1]
        grid = ValueGrid(keys, (1.7, 2.3), 0.31, range(1, N + 2), range(N + 1))
        rules = boxed(["take segment i:   (i, c) → (i+1, c+1),  pays 0",
                       "break at a 0:   (i, c) → (i+1, 0),  pays c,",
                       "    only if c = 0 or the open block sells",
                       "end of stick:   pays c if the open block sells, else −∞",
                       "V[i][c] = best of the allowed moves;  answer V[1][0]",
                       "about N²/2 states, two moves each:  Θ(N²)"],
                      size=0.24, center=(-3.2, 0.2, 0))

        self.play(FadeIn(stick.segments()), FadeIn(stick.indices()), FadeIn(rules),
                  FadeIn(grid.empty()), FadeIn(grid.headers("i", "c")),
                  panel.say("V[i][c]: the most still sellable from segment i on, with "
                            "c segments open. Row i = 14 is the end of the stick."))
        self.wait(2.5)

        for i in range(N + 1, 0, -1):
            row = []
            for c in range(N + 1):
                if (i, c) not in grid.keys:
                    continue
                value, choice = trace.V[(i, c)], trace.choice[(i, c)]
                fill = IMPOSSIBLE if value == NEG else (BREAK if choice == "break" else FAINT)
                row.append(grid.filled((i, c), show(value), fill, "#90A4AE" if value == NEG else INK))
            words = {N + 1: f"Row {N + 1}, the end: c open segments are paid if that block "
                            "sells, −∞ if it does not, 0 if nothing is open.",
                     N: f"Row {N}: A[{N}] = {A[N]}, so only take is allowed: "
                        f"V[{N}][c] = V[{N + 1}][c+1]. Green cells are breaks."}
            text = words[i] if i in words else (
                f"Row {i}: A[{i}] = {A[i]}"
                + (", a 0: break competes with take." if A[i] == 0 else ", a 1: take only."))
            self.play(LaggedStart(*[FadeIn(cell) for cell in row], lag_ratio=0.08),
                      panel.say(text), run_time=0.9 if i >= N else 0.5)
            self.wait(1.6 if i >= N else 0.35)

        start = grid.highlight((1, 0))
        self.play(FadeIn(start), panel.say(
            f"V[1][0] = {trace.V[(1, 0)]}. Now follow the moves that achieve it, "
            "from segment 1 with nothing open."))
        self.wait(1.5)

        trail, open_from, open_frame = VGroup(start), 1, VGroup()
        for (i, c, move), (next_i, next_c, _) in zip(trace.path, trace.path[1:]):
            arrow = Arrow(grid.center((i, c)), grid.center((next_i, next_c)), buff=0.08,
                          stroke_width=3, color=SOLD if move == "take" else VALID,
                          max_tip_length_to_length_ratio=0.25)
            extra = VGroup(arrow, grid.highlight((next_i, next_c), SOLD, 3))
            replaced = open_frame
            if move == "take":
                open_frame = stick.frame(open_from, i, SOLD, 3)
                extra.add(open_frame)
                words = f"take segment {i} ({A[i]}): {c + 1} open."
            elif c > 0:
                extra.add(stick.bracket(open_from, i - 1, SOLD, text=str(c)), stick.dim(i))
                words = (f"break at segment {i}, a 0: the open block {STICK[open_from - 1:i - 1]} "
                         f"sells, pays {c}; the 0 is dropped.")
            else:
                extra.add(stick.dim(i))
                words = f"break at segment {i}, a 0, with nothing open: skip it, pays 0."
            if move != "take":
                open_from, open_frame = i + 1, VGroup()
            self.play(FadeIn(extra), FadeOut(replaced), panel.say(f"V[{i}][{c}]: {words}"),
                      run_time=0.6)
            trail.add(extra)
            self.wait(0.6)
        last_i, last_c, _ = trace.path[-1]
        self.play(FadeIn(stick.bracket(open_from, N, SOLD, text=str(last_c))), panel.say(
            f"End of stick with {STICK[open_from - 1:]} open: it sells, pays {last_c}. "
            f"Total {trace.V[(1, 0)]}, as Methods 1 and 2.\n"
            f"Only row i+1 is read to fill row i: two rows of memory suffice."))
        self.wait(4)
