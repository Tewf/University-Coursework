"""Chapter 7: the five methods side by side. Every answer is recomputed on the
film's stick, and every step count is measured, at N = 13 and at the
handout's N = 200, on a log scale.

    manim -qh summary_scene.py Summary"""

import math

from manim import DOWN, LEFT, RIGHT, UP, FadeIn, GrowFromEdge, LaggedStart, Rectangle, Scene, VGroup

from candy_model import (bellman_counter, interval_dp, linear_bellman, linear_prefix,
                         operation_counts, prefix_dp)
from captions import Panel, open_chapter
from drawing import GREEDY, INK, SOLD, VALID, label
from film import A, N, STICK

ROW_TOP, ROW_STEP = 1.95, 0.62
BAR_LEFT, BAR_UNIT = 1.1, 0.68  # one decade of steps per BAR_UNIT


class Summary(Scene):
    def construct(self):
        open_chapter(self, 7, "Five exact methods, one answer",
                     "Same stick, same optimum; what changes is how many steps it takes "
                     "to be sure.")
        panel = Panel(self)
        small, large = operation_counts(N), operation_counts(200)
        rows = [("Method 1", "interval DP", "Θ(N³)", interval_dp(A).F[(1, N)], "Method 1"),
                ("Method 2", "last sold block", "Θ(N²)", prefix_dp(A).f[N], "Method 2"),
                ("Method 3", "Bellman counter", "Θ(N²)", bellman_counter(A).V[(1, 0)], "Method 3"),
                ("Method 4", "Method 2 + running max", "Θ(N)", linear_prefix(A)[0], "Methods 4, 5"),
                ("Method 5", "Method 3 + running max", "Θ(N)", linear_bellman(A)[0], "Methods 4, 5")]

        header = VGroup(label("method", 0.27, INK, "BOLD").move_to([-5.6, ROW_TOP + 0.6, 0]),
                        label("time", 0.27, INK, "BOLD").move_to([-2.35, ROW_TOP + 0.6, 0]),
                        label(f"answer on {STICK}", 0.27, INK, "BOLD").move_to([-0.6, ROW_TOP + 0.6, 0]),
                        label("steps at N = 200, worst-case stick, log scale", 0.27, INK, "BOLD")
                        .move_to([BAR_LEFT + 2.6, ROW_TOP + 0.6, 0]))
        self.play(FadeIn(header), panel.say(
            f"Each method run again on {STICK}, and each one's inner-loop steps counted "
            f"on a stick of 13 and of 200."))

        lines, bars = VGroup(), []
        for index, (name, idea, time, answer, key) in enumerate(rows):
            y = ROW_TOP - index * ROW_STEP
            colour = GREEDY if "³" in time else (SOLD if "²" in time else VALID)
            lines.add(VGroup(label(name, 0.27, INK, "BOLD").move_to([-6.25, y, 0], aligned_edge=LEFT),
                             label(idea, 0.22).move_to([-6.25, y - 0.22, 0], aligned_edge=LEFT),
                             label(time, 0.3, colour).move_to([-2.35, y, 0]),
                             label(str(answer), 0.34, INK, "BOLD").move_to([-0.6, y, 0])))
            steps = large[key]
            width = max(math.log10(steps), 0.05) * BAR_UNIT
            bar = Rectangle(width=width, height=0.32, fill_color=colour, fill_opacity=0.85,
                            stroke_width=0).move_to([BAR_LEFT + width / 2, y, 0])
            bars.append(VGroup(bar, label(f"{steps:,}   (N = 13: {small[key]})", 0.24)
                               .next_to(bar, RIGHT, buff=0.15)))
        self.play(LaggedStart(*[FadeIn(line) for line in lines], lag_ratio=0.3), run_time=2)
        self.wait(1)
        self.play(LaggedStart(*[GrowFromEdge(bar, LEFT) for bar in bars], lag_ratio=0.3),
                  panel.say(f"All five answer {rows[0][3]}, the brute force's value. At N = 200: "
                            f"{large['Method 1']:,} steps for Method 1, {large['Method 2']:,} "
                            f"for Methods 2 and 3, {large['Methods 4, 5']} for 4 and 5."),
                  run_time=2.5)
        self.wait(3)

        brute_steps = 2 ** 199 * 200
        screens = math.log10(brute_steps) * BAR_UNIT / 14.2  # frame width, in units
        brute = label(f"brute force at N = 200:  2^199 × 200 ≈ {brute_steps:.1e} steps, "
                      f"a bar {screens:.0f} screens wide at this scale", 0.25, GREEDY)
        brute.move_to([0.4, ROW_TOP - 5 * ROW_STEP - 0.05, 0])
        self.play(FadeIn(brute), panel.say(
            "Interval → prefix: one split (the last block) instead of any split inside.  "
            "Prefix → linear: the walk P moves by ±1,\nso the best candidate below "
            "(Method 4) or above (Method 5) the current height is kept in O(1). "
            "Θ(N) is optimal: the input must be read."))
        self.wait(6)
