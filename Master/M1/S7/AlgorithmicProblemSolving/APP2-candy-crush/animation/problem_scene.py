"""Chapter 1: the stick, the walk that makes a piece's test one comparison,
and why greedy is not enough.

    manim -qh problem_scene.py Problem"""

from manim import DOWN, UP, Create, FadeIn, FadeOut, LaggedStart, Scene, VGroup

from candy_model import brute_force, greedy_longest_first, interval_dp
from captions import Panel, open_chapter
from drawing import GREEDY, SOLD, VALID, label
from film import A, N, P, STICK, left_zone


class Problem(Scene):
    def construct(self):
        open_chapter(self, 1, "The stick, and its walk",
                     "Break the stick; a piece sells only with strictly more berry (1) "
                     "than lime (0). Maximise the length sold.")
        panel = Panel(self)
        stick, walk = left_zone(size=0.9, top=2.55, zero_y=-0.25, unit=0.55, left=-5.85)

        self.play(LaggedStart(*[FadeIn(s, shift=DOWN * 0.2) for s in stick.segments()],
                              lag_ratio=0.12), FadeIn(stick.indices()),
                  panel.say(f"The stick {STICK}: N = {N} segments, A[1..{N}]. "
                            "Berry = 1 (sweet), lime = 0 (sour)."), run_time=2.2)
        self.wait(1.5)

        self.play(FadeIn(walk.grid()), FadeIn(walk.dot(0)),
                  panel.say("Read it as a walk. P[k] = sweet − sour among the first k "
                            "segments:\neach 1 steps up, each 0 steps down. "
                            "Point j sits under the cut before segment j + 1."))
        self.play(LaggedStart(*[Create(walk.step(k)) for k in range(1, N + 1)],
                              lag_ratio=0.6), FadeIn(walk.dots()), run_time=4)
        self.wait(1)

        # Lemma 1, once true and once false.
        for (l, r) in ((1, 5), (2, 4)):
            sells = P[r] > P[l - 1]
            colour = VALID if sells else GREEDY
            marks = VGroup(stick.frame(l, r, colour), walk.dot(l - 1, colour, 0.1),
                           walk.dot(r, colour, 0.1), walk.level_from(l - 1, r, colour))
            verdict = (f"sells: P[{r}] = {P[r]} > P[{l - 1}] = {P[l - 1]}" if sells else
                       f"does not sell: P[{r}] = {P[r]} ≤ P[{l - 1}] = {P[l - 1]}")
            self.play(FadeIn(marks), panel.say(
                f"The piece A[{l}..{r}] = {STICK[l - 1:r]} {verdict}.\n"
                "A piece sells exactly when the walk ends higher than it started: "
                "one comparison, O(1)."))
            self.wait(2.6)
            self.play(FadeOut(marks), run_time=0.4)

        greedy = greedy_longest_first(A)
        greedy_total = sum(r - l + 1 for l, r in greedy)
        marks = VGroup(*[stick.bracket(l, r, GREEDY, below=True, text=str(r - l + 1))
                         for l, r in greedy])
        longest = max(greedy, key=lambda block: block[1] - block[0])
        self.play(FadeIn(marks), panel.say(
            f"Greedy, longest sellable piece first: {STICK[longest[0] - 1:longest[1]]} "
            f"({longest[1] - longest[0] + 1}), then what is left on each side.\n"
            f"Total {greedy_total}."))
        self.wait(2.8)

        best = interval_dp(A)
        optimum = VGroup(*[stick.bracket(l, r, SOLD, text=str(r - l + 1))
                           for l, r in best.pieces])
        names = " and ".join(STICK[l - 1:r] for l, r in best.pieces)
        self.play(FadeOut(marks), FadeIn(optimum), panel.say(
            f"The optimum sells {names}: {best.F[(1, N)]}, and checking all "
            f"2^{N - 1} = {2 ** (N - 1)} breakings agrees ({brute_force(A)}).\n"
            "At N = 200 that is 2^199 breakings: the next five chapters solve it exactly "
            "in N³, N², and N steps."))
        self.wait(4)
