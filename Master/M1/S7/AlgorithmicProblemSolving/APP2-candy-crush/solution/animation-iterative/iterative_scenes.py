"""Two films of the iterative dynamic program, one per report version, each run
on the same sticks: every (i, j) step of the inner loop, with the pseudocode
line it executes lit, then RecoverCuts walking cut[] back from N.

- `FinalReport`: the final report's Algorithm 1 (candidate = dp[j] + g(j, i))
  and its separate Algorithm 2, RecoverCuts.
- `FirstReport`: the first report's Algorithm 1, whose test is read through the
  prefix balance (Lemma 1: the piece sells iff P[i] > P[j]); its RecoverCuts
  is lines 10-15 of the same listing.

Every number on screen is read off `iterative_model.run`."""

from __future__ import annotations

from manim import (DOWN, LEFT, PI, RIGHT, UP, AnimationGroup, ArcBetweenPoints,
                   Create, DashedLine, DashedVMobject, Dot, FadeIn, FadeOut,
                   Indicate, Line, Rectangle, RoundedRectangle, Scene, Square,
                   Text, VGroup, Write, config)

from iterative_model import run

config.background_color = "#FFFFFF"

BERRY = "#AD1457"   # sweet segment, 1
LIME = "#7CB342"    # sour segment, 0
SOLD = "#1F4E79"    # a sold piece, the recovered route
CURRENT = "#E65100" # the prefix i being solved, the code line running
VALID = "#2E7D32"   # dp[j], the prefix the candidate builds on
GREY = "#90A4AE"
INK = "#263238"
FAINT = "#ECEFF1"
MONO = "DejaVu Sans Mono"

STICKS = ["101", "1001", "1001100011001"]
# Prefixes whose inner loop is played slowly, line by line; the others run fast.
SLOW = {"101": {1, 2, 3}, "1001": {1, 2, 3, 4}, "1001100011001": {5, 10, 13}}


def words(text, size=22, color=INK, weight="NORMAL", font="DejaVu Sans"):
    for ascii_form, symbol in (("<-", "←"), (">=", "≥"), ("<=", "≤"), ("->", "→")):
        text = text.replace(ascii_form, symbol)
    return Text(text or " ", font_size=size, color=color, weight=weight, font=font)


class Listing:
    """The pseudocode, one Text per numbered line, and a bar behind the lines
    being executed."""

    def __init__(self, lines, center, width, size=17):
        self.lines = VGroup(*[words(f"{n:>2}  {t}", size, INK, font=MONO)
                              for n, t in enumerate(lines, start=1)])
        self.lines.arrange(DOWN, aligned_edge=LEFT, buff=0.13)
        if self.lines.width > width:
            self.lines.scale_to_fit_width(width)
        self.lines.move_to(center)
        self.frame = RoundedRectangle(width=width + 0.3, height=self.lines.height + 0.35,
                                      corner_radius=0.08, stroke_color=SOLD, stroke_width=1,
                                      fill_color=SOLD, fill_opacity=0.03).move_to(self.lines)
        self.width = width + 0.2
        self.bar = self.bar_for([1]).set_opacity(0)

    def bar_for(self, numbers):
        chosen = VGroup(*[self.lines[n - 1] for n in numbers])
        return Rectangle(width=self.width, height=chosen.height + 0.1, stroke_width=0,
                         fill_color=CURRENT, fill_opacity=0.18).move_to(
            [self.frame.get_center()[0], chosen.get_center()[1], 0])

    def light(self, numbers):
        return self.bar.animate.become(self.bar_for(numbers))

    def group(self):
        return VGroup(self.frame, self.bar, self.lines)


class Board:
    """The stick, and under it the table of dp and cut (and P, for the first
    report), one column per border i so that dp[i] sits under border i."""

    def __init__(self, r, with_P):
        self.r, self.n = r, len(r.stick)
        self.s = min(0.85, 6.5 / self.n)
        self.left, self.top = -5.55, 2.7
        self.rows = ["i"] + (["P[i]"] if with_P else []) + ["dp[i]", "cut[i]"]
        self.rh = 0.44
        self.table_top = self.top - self.s - 0.3
        self.cells = {}

    def x(self, j):
        return self.left + j * self.s

    def seg_center(self, k):
        return [self.x(k) - self.s / 2, self.top - self.s / 2, 0]

    def cell_center(self, row, i):
        return [self.x(i), self.table_top - (self.rows.index(row) + 0.5) * self.rh, 0]

    @property
    def table_bottom(self):
        return self.table_top - len(self.rows) * self.rh

    def stick(self):
        group = VGroup()
        for k in range(1, self.n + 1):
            colour = BERRY if self.r.A[k] == 1 else LIME
            sq = Square(self.s * 0.9, fill_color=colour, fill_opacity=1,
                        stroke_width=0).move_to(self.seg_center(k))
            group.add(VGroup(sq, words(str(self.r.A[k]), int(self.s * 44), "#FFFFFF", "BOLD")
                             .move_to(sq)))
        return group

    def segment_numbers(self):
        return VGroup(*[words(str(k), 15, GREY).move_to(self.seg_center(k))
                        .shift(UP * (self.s / 2 + 0.17)) for k in range(1, self.n + 1)])

    def cell_text(self, row, i, value, colour=INK, weight="NORMAL"):
        return words(str(value), 20, colour, weight).move_to(self.cell_center(row, i))

    def table(self):
        group = VGroup()
        for row in self.rows:
            group.add(words(row, 18, INK, "BOLD").next_to(
                [self.x(0) - self.s / 2, self.cell_center(row, 0)[1], 0], LEFT, buff=0.15))
            for i in range(self.n + 1):
                box = Rectangle(width=self.s, height=self.rh, stroke_color=INK,
                                stroke_opacity=0.18, stroke_width=1,
                                fill_color=FAINT if row == "i" else "#FFFFFF",
                                fill_opacity=1).move_to(self.cell_center(row, i))
                group.add(box)
        for i in range(self.n + 1):
            self.cells[("i", i)] = self.cell_text("i", i, i, INK, "BOLD")
            if "P[i]" in self.rows:
                self.cells[("P[i]", i)] = self.cell_text("P[i]", i, self.r.P[i], INK)
            self.cells[("dp[i]", i)] = self.cell_text("dp[i]", i, 0, GREY)
            self.cells[("cut[i]", i)] = self.cell_text("cut[i]", i, 0, GREY)
        group.add(*self.cells.values())
        return group

    def column_box(self, i, colour=CURRENT):
        h = len(self.rows) * self.rh
        return Rectangle(width=self.s, height=h, stroke_color=colour, stroke_width=3.5).move_to(
            [self.x(i), self.table_top - h / 2, 0])

    def cell_box(self, row, i, colour=VALID):
        return Rectangle(width=self.s * 0.94, height=self.rh * 0.9, stroke_color=colour,
                         stroke_width=3.5).move_to(self.cell_center(row, i))

    def piece_frame(self, j, i, colour):
        return Rectangle(width=(i - j) * self.s, height=self.s * 1.12, stroke_color=colour,
                         stroke_width=4.5).move_to(
            [(self.x(j) + self.x(i)) / 2, self.top - self.s / 2, 0])

    def dim(self, k):
        return Square(self.s * 0.9, fill_color="#FFFFFF", fill_opacity=0.72,
                      stroke_width=0).move_to(self.seg_center(k))


class IterativeFilm(Scene):
    TITLE = ""
    WITH_P = False
    CODE: list = []
    RECOVER: list | None = None  # a separate listing; None: lines of CODE
    LINES: dict = {}

    # ------------------------------------------------------------- framing

    def caption(self, text):
        new = words(text, 21, INK).move_to(self.cap_box)
        if new.width > self.cap_box.width - 0.4:
            new.scale_to_fit_width(self.cap_box.width - 0.4)
        self.remove(self.cap)
        self.cap = new
        return FadeIn(new)

    def info_lines(self, rows):
        group = VGroup(*[words(t, 21, c) for t, c in rows])
        group.arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        if group.width > 8.1:
            group.scale_to_fit_width(8.1)
        return group.move_to([0, self.info_y, 0]).align_to([-6.75, 0, 0], LEFT)

    def set_info(self, rows, animate=True):
        new = self.info_lines(rows)
        old, self.info = self.info, new
        self.remove(old)
        if animate:
            return FadeIn(new)
        self.add(new)
        return None

    def set_cell(self, row, i, value, colour, weight="NORMAL"):
        old = self.board.cells[(row, i)]
        new = self.board.cell_text(row, i, value, colour, weight)
        self.board.cells[(row, i)] = new
        self.remove(old)
        self.add(new)
        return new

    def construct(self):
        title = words(self.TITLE, 26, INK, "BOLD").to_edge(UP, buff=0.2)
        self.add(title)
        self.cap_box = RoundedRectangle(width=13.7, height=0.62, corner_radius=0.08,
                                        stroke_color=SOLD, stroke_width=1, fill_color=SOLD,
                                        fill_opacity=0.04).move_to([0, -3.62, 0])
        self.cap = words("", 21)
        self.add(self.cap_box)
        self.intro()
        for stick in STICKS:
            self.instance(stick)
        self.outro()

    def intro(self):
        lines = [
            "A stick of sweet 1s and sour 0s is cut into pieces;",
            "a piece sells if it has strictly more 1s than 0s.",
            "dp[i] = best sellable length of the prefix A[1..i]; the answer is dp[N].",
            "For each i, the inner loop tries every last piece A[j+1..i], j = i-1 down to 0.",
        ]
        text = VGroup(*[words(t, 26) for t in lines]).arrange(DOWN, buff=0.28)
        self.play(FadeIn(text, shift=UP * 0.2), run_time=1.2)
        self.wait(4.5)
        self.play(FadeOut(text), run_time=0.5)

    def outro(self):
        rows = [words(f"{s}   ->   dp[N] = {run(s).dp[-1]},  cuts = {run(s).cuts},  "
                      f"{len(s) * (len(s) + 1) // 2} inner steps = N(N+1)/2", 24, INK, font=MONO)
                for s in STICKS]
        group = VGroup(*rows).arrange(DOWN, aligned_edge=LEFT, buff=0.35).move_to([0, 0.5, 0])
        if group.width > 13:
            group.scale_to_fit_width(13)
        self.play(FadeIn(group), self.caption(
            "Θ(N²) time: prefix i tries its i possible last pieces. Θ(N) space: the arrays dp and cut."),
            run_time=1)
        self.wait(5)

    # ------------------------------------------------------------ one stick

    def instance(self, stick):
        r = run(stick)
        n = len(stick)
        board = self.board = Board(r, self.WITH_P)
        self.info_y = (board.table_bottom - 3.25) / 2 - 0.05
        L = self.LINES

        tag = words(f"stick  {stick}   (N = {n})", 22, SOLD, "BOLD").move_to([0, 3.32, 0])
        seg, nums, table = board.stick(), board.segment_numbers(), board.table()
        code = Listing(self.CODE, [4.35, 0.15, 0], 5.0)
        self.code = code
        self.info = VGroup()
        self.play(FadeIn(tag), FadeIn(seg, lag_ratio=0.1), FadeIn(nums), run_time=1)
        self.play(FadeIn(table), FadeIn(code.group()), run_time=1)
        self.play(code.light(L["init"]),
                  self.caption("Line 1: every dp[i] and cut[i] starts at 0 (grey: not final yet)."),
                  run_time=0.8)
        self.wait(1.5)

        column = board.column_box(0).set_opacity(0)
        jbox = board.cell_box("dp[i]", 0).set_opacity(0)
        frame = board.piece_frame(0, 1, GREY).set_opacity(0)
        pboxes = VGroup(board.cell_box("P[i]", 0, CURRENT), board.cell_box("P[i]", 0, VALID)) \
            if self.WITH_P else VGroup()
        pboxes.set_opacity(0)
        self.add(column, jbox, frame, pboxes)

        by_i = {}
        for st in r.steps:
            by_i.setdefault(st.i, []).append(st)

        for i in range(1, n + 1):
            slow = i in SLOW[stick]
            self.set_cell("dp[i]", i, 0, CURRENT, "BOLD")
            self.set_cell("cut[i]", i, 0, CURRENT)
            intro_text = (f"i = {i}: solve the prefix A[1..{i}] = {stick[:i]}. "
                          f"Try each last piece A[j+1..{i}], j from {i - 1} down to 0.")
            anims = [column.animate.become(board.column_box(i)), code.light(L["outer"])]
            info = self.set_info([(f"i = {i}    ones = 0    zeros = 0", INK)], animate=slow)
            if info:
                anims.append(info)
            if slow:
                anims.append(self.caption(intro_text))
            self.play(*anims, run_time=0.7 if slow else 0.25)
            if slow:
                self.wait(0.8)
            for st in by_i[i]:
                self.step(st, frame, jbox, pboxes, slow, stick)
            self.set_cell("dp[i]", i, r.dp[i], INK, "BOLD")
            self.set_cell("cut[i]", i, r.cut[i], INK, "BOLD")
            if slow:
                self.play(self.caption(
                    f"Loop over j done: dp[{i}] = {r.dp[i]} is final, and cut[{i}] = {r.cut[i]} "
                    f"is the border before its last piece."), run_time=0.6)
                self.wait(1.4)
        self.play(frame.animate.set_opacity(0), jbox.animate.set_opacity(0),
                  pboxes.animate.set_opacity(0),
                  column.animate.become(board.column_box(n, SOLD)),
                  code.light(L["done"]),
                  self.caption(f"The table is full: dp[{n}] = {r.dp[n]} is the maximum sellable length."),
                  run_time=0.8)
        self.wait(1.6)
        self.recover(r, column)
        everything = [m for m in self.mobjects if m not in (self.cap_box, self.cap)
                      and m is not self.mobjects[0]]
        self.play(*[FadeOut(m) for m in everything], run_time=0.7)

    # ------------------------------------------------------- one (i, j) step

    def step(self, st, frame, jbox, pboxes, slow, stick):
        board, L, code = self.board, self.LINES, self.code
        i, j = st.i, st.j
        piece = stick[j:i]
        colour = SOLD if st.sells else GREY
        count_line = (f"i = {i}   j = {j}   piece A[{j + 1}..{i}] = {piece}    "
                      f"ones = {st.ones}   zeros = {st.zeros}", INK)
        test_line = self.test_line(st)
        cand_line = self.candidate_line(st)
        if st.accepted:
            verdict = (f"{st.candidate} >= dp[{i}] = {st.best_before}   ->   dp[{i}] <- {st.candidate},"
                       f"  cut[{i}] <- {j}", CURRENT)
        else:
            verdict = (f"{st.candidate} < dp[{i}] = {st.best_before}   ->   keep dp[{i}] = "
                       f"{st.best_before}", GREY)
        count_lines = L["one"] if board.r.A[j + 1] == 1 else L["zero"]
        p_anims = []
        if self.WITH_P:
            p_anims = [pboxes[0].animate.become(board.cell_box("P[i]", i, CURRENT)),
                       pboxes[1].animate.become(board.cell_box("P[i]", j, VALID))]

        if not slow:
            self.set_info([count_line, test_line, cand_line, verdict], animate=False)
            anims = [frame.animate.become(board.piece_frame(j, i, colour)),
                     jbox.animate.become(board.cell_box("dp[i]", j)),
                     code.light(L["update"] if st.accepted else L["test"]), *p_anims]
            if st.accepted:
                self.set_cell("dp[i]", i, st.candidate, CURRENT, "BOLD")
                self.set_cell("cut[i]", i, j, CURRENT)
            self.play(*anims, run_time=0.22)
            return

        # a) the piece grows by A[j+1]; one counter moves
        self.play(frame.animate.become(board.piece_frame(j, i, colour)),
                  code.light([L["inner"][0]] + count_lines),
                  self.set_info([count_line]), *p_anims, run_time=0.6)
        self.wait(0.3)
        # b) the candidate
        self.play(jbox.animate.become(board.cell_box("dp[i]", j)),
                  code.light(L["cand_sell"] if st.sells else L["cand"]),
                  self.set_info([count_line, test_line, cand_line]), run_time=0.6)
        self.wait(0.7)
        # c) the comparison
        anims = [code.light(L["update"] if st.accepted else L["test"]),
                 self.set_info([count_line, test_line, cand_line, verdict])]
        self.play(*anims, run_time=0.6)
        if st.accepted:
            new = self.set_cell("dp[i]", i, st.candidate, CURRENT, "BOLD")
            self.set_cell("cut[i]", i, j, CURRENT)
            self.play(Indicate(new, color=CURRENT, scale_factor=1.4), run_time=0.5)
        self.wait(0.6)

    def test_line(self, st):
        raise NotImplementedError

    def candidate_line(self, st):
        raise NotImplementedError

    # -------------------------------------------------------- RecoverCuts

    def recover(self, r, column):
        board, L = self.board, self.LINES
        n = len(r.stick)
        if self.RECOVER:
            new_code = Listing(self.RECOVER, [4.35, 0.15, 0], 5.0, size=19)
            self.play(FadeOut(self.code.group()), FadeIn(new_code.group()), run_time=0.7)
            self.code = new_code
        code = self.code
        self.remove(self.info)
        # the borders 0..N as the vertices of the graph cut[] describes
        gy = board.table_bottom - 1.75
        nodes = VGroup(*[Dot([board.x(k), gy, 0], radius=0.05, color=INK)
                         for k in range(n + 1)])
        labels = VGroup(*[words(str(k), 15, GREY).next_to(nodes[k], DOWN, buff=0.08)
                          for k in range(n + 1)])
        cuts_text = words("cuts = [ ]", 22, SOLD, "BOLD", MONO).move_to([-1.3, gy - 0.62, 0])
        cuts_text.align_to([-6.75, 0, 0], LEFT)
        marker = board.column_box(n, SOLD)
        self.play(FadeIn(nodes), FadeIn(labels), FadeIn(cuts_text),
                  code.light(L["r_init"]),
                  self.caption(f"RecoverCuts: start at i = N = {n} and follow cut[] back to 0. "
                               "Each step is one piece."),
                  run_time=0.9)
        self.wait(1.5)
        cut_marks, arcs = VGroup(), VGroup()
        here = Dot([board.x(n), gy, 0], radius=0.11, color=CURRENT)
        self.play(FadeIn(here), run_time=0.3)
        for b in r.back:
            i, j = b.i, b.j
            piece = r.stick[j:i]
            sells = piece.count("1") > piece.count("0")
            box = board.cell_box("cut[i]", i, CURRENT)
            self.play(code.light(L["r_loop"]), column.animate.become(board.column_box(i, SOLD)),
                      run_time=0.4)
            arc = ArcBetweenPoints([board.x(j), gy, 0], [board.x(i), gy, 0], angle=-PI / 2,
                                   color=SOLD if sells else GREY, stroke_width=4)
            if not sells:
                arc = DashedVMobject(arc, num_dashes=max(6, 3 * (i - j)))
            tag = words(f"+{i - j}  {piece}" if sells else f"+0  {piece}", 19,
                        SOLD if sells else GREY).next_to(arc, UP, buff=0.05)
            self.play(FadeIn(box), code.light(L["r_j"]), Create(arc), FadeIn(tag),
                      self.caption(f"j = cut[{i}] = {j}: the last piece of A[1..{i}] is "
                                   f"A[{j + 1}..{i}] = {piece}, "
                                   + ("sold." if sells else "discarded (it does not sell).")),
                      run_time=0.9)
            arcs.add(arc, tag)
            self.wait(1.0)
            new_cuts = words("cuts = [" + ", ".join(map(str, b.cuts)) + "]", 22, SOLD, "BOLD",
                             MONO).move_to(cuts_text).align_to(cuts_text, LEFT)
            if b.appended:
                mark = DashedLine([board.x(j), board.top + 0.12, 0],
                                  [board.x(j), board.top - board.s - 0.12, 0],
                                  color=CURRENT, stroke_width=5, dash_length=0.06)
                cut_marks.add(mark)
                self.play(code.light(L["r_app"]), Create(mark),
                          FadeOut(cuts_text), FadeIn(new_cuts),
                          self.caption(f"j = {j} > 0, so a cut after position {j} is appended."),
                          run_time=0.8)
            else:
                self.play(code.light(L["r_app"]), FadeOut(cuts_text), FadeIn(new_cuts),
                          self.caption("j = 0 is the start of the stick, not a cut: "
                                       "nothing appended."), run_time=0.8)
            cuts_text = new_cuts
            self.wait(0.8)
            self.play(code.light(L["r_step"]), FadeOut(box),
                      here.animate.move_to([board.x(j), gy, 0]), run_time=0.6)
        final = words("cuts = [" + ", ".join(map(str, r.cuts)) + "]", 22, SOLD, "BOLD",
                      MONO).move_to(cuts_text).align_to(cuts_text, LEFT)
        self.play(code.light(L["r_rev"]), FadeOut(cuts_text), FadeIn(final),
                  self.caption("i = 0: the loop stops. Reverse the list so the cuts read left to right."),
                  run_time=0.8)
        self.wait(1.0)
        # the partition the cuts describe
        borders = [0] + r.cuts + [n]
        shading, frames = VGroup(), VGroup()
        pieces_text = []
        for a, b in zip(borders, borders[1:]):
            piece = r.stick[a:b]
            if piece.count("1") > piece.count("0"):
                frames.add(board.piece_frame(a, b, SOLD))
            else:
                shading.add(*[board.dim(k) for k in range(a + 1, b + 1)])
            pieces_text.append(piece)
        self.play(code.light(L["r_ret"]), FadeIn(shading), Create(frames),
                  self.caption(f"return ({r.dp[n]}, {r.cuts}):  " + " | ".join(pieces_text)
                               + f"   sells {r.dp[n]} cm."),
                  run_time=1.0)
        self.wait(3.0)


class FinalReport(IterativeFilm):
    TITLE = "APP2 - iterative DP, final report (Algorithms 1 and 2)"
    CODE = [
        "dp[0..N] <- 0; cut[0..N] <- 0",
        "for i <- 1 to N do",
        "  ones <- 0; zeros <- 0",
        "  for j <- i-1 downto 0 do",
        "    if A[j+1] = 1 then ones <- ones+1",
        "    else zeros <- zeros+1",
        "    candidate <- dp[j]",
        "    if ones > zeros then",
        "      candidate <- candidate + (i-j)",
        "    if candidate >= dp[i] then",
        "      dp[i] <- candidate",
        "      cut[i] <- j",
        "cuts <- RecoverCuts(cut, N)",
        "return (dp[N], cuts)",
    ]
    RECOVER = [
        "function RecoverCuts(cut, N)",
        "  cuts <- [ ]; i <- N",
        "  while i > 0 do",
        "    j <- cut[i]",
        "    if j > 0 then Append(cuts, j)",
        "    i <- j",
        "  Reverse(cuts)",
        "  return cuts",
    ]
    LINES = dict(init=[1], outer=[2, 3], inner=[4], one=[5], zero=[6],
                 cand=[7, 8], cand_sell=[7, 8, 9], test=[10], update=[10, 11, 12],
                 done=[13, 14], r_init=[1, 2], r_loop=[3], r_j=[4], r_app=[5], r_step=[6],
                 r_rev=[7], r_ret=[8])

    def test_line(self, st):
        if st.sells:
            return (f"ones > zeros: sells,  g({st.j}, {st.i}) = {st.i} - {st.j} = {st.gain}", SOLD)
        return (f"ones <= zeros: does not sell,  g({st.j}, {st.i}) = 0", GREY)

    def candidate_line(self, st):
        return (f"candidate = dp[{st.j}] + g({st.j}, {st.i}) = {st.candidate - st.gain} + "
                f"{st.gain} = {st.candidate}", INK)


class FirstReport(IterativeFilm):
    TITLE = "APP2 - iterative DP, first report (Algorithm 1, prefix balance P)"
    WITH_P = True
    CODE = [
        "dp[0..N] <- 0; cut[0..N] <- 0",
        "for i <- 1 to N do",
        "  ones <- 0; zeros <- 0",
        "  for j <- i-1 to 0 do   // A[j+1..i]",
        "    if A[j+1] = 1 then ones <- ones+1",
        "    else zeros <- zeros+1",
        "    candidate <- dp[j] + (i-j)*[ones > zeros]",
        "    if candidate >= dp[i] then",
        "      dp[i] <- candidate; cut[i] <- j",
        "return (dp[N], RecoverCuts(cut, N))",
        "Function RecoverCuts(cut, N):",
        "  cuts <- [ ]; i <- N",
        "  while i > 0 do",
        "    j <- cut[i]; if j > 0 then append j",
        "    i <- j",
        "  return cuts reversed",
    ]
    LINES = dict(init=[1], outer=[2, 3], inner=[4], one=[5], zero=[6],
                 cand=[7], cand_sell=[7], test=[8], update=[8, 9],
                 done=[10], r_init=[11, 12], r_loop=[13], r_j=[14], r_app=[14], r_step=[15],
                 r_rev=[16], r_ret=[16])

    def test_line(self, st):
        P = self.board.r.P
        d = P[st.i] - P[st.j]
        rel = ">" if st.sells else "<="
        pj = f"({P[st.j]})" if P[st.j] < 0 else str(P[st.j])
        return (f"Lemma 1: P[{st.i}] - P[{st.j}] = {P[st.i]} - {pj} = {d} {rel} 0"
                f"   ->   {'sells' if st.sells else 'does not sell'}", SOLD if st.sells else GREY)

    def candidate_line(self, st):
        bit = 1 if st.sells else 0
        return (f"candidate = dp[{st.j}] + ({st.i}-{st.j})*{bit} = {st.candidate - st.gain} + "
                f"{st.gain} = {st.candidate}", INK)
