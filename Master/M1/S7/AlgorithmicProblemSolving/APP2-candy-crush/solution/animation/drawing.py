"""Where the stick, its prefix walk and the DP tables go on the Manim canvas.

One role: coordinates and mobjects, no animation. The walk is drawn under the
stick with cut j (the border before segment j+1) straight below that border,
so "the block A[l..r]" and "the points P[l-1], P[r]" line up by eye."""

from __future__ import annotations

from manim import (DOWN, LEFT, RIGHT, UP, Dot, DashedLine, Line, Rectangle,
                   RoundedRectangle, Square, Text, VGroup)

BERRY = "#AD1457"   # a sweet segment, 1
LIME = "#7CB342"    # a sour segment, 0
SOLD = "#1F4E79"    # a sold block, the route of a DP
GREEDY = "#E65100"  # the greedy choice, and a highlighted cell
VALID = "#2E7D32"   # a candidate the recurrence may use
INK = "#263238"
FAINT = "#ECEFF1"
MINUS_INFINITY = "−∞"


def label(text, size=0.3, color=INK, weight="NORMAL"):
    return Text(text, color=color, weight=weight).scale(size)


def show(value):
    return MINUS_INFINITY if value == float("-inf") else str(value)


class StickDrawing:
    """Segments A[1..N] as squares of side `size`; `left` is the x of border 0."""

    def __init__(self, A, left, top, size):
        self.A, self.left, self.top, self.size = A, left, top, size
        self.n = len(A) - 1

    def border_x(self, j):
        return self.left + j * self.size

    def center(self, k):
        return [self.left + (k - 0.5) * self.size, self.top - self.size / 2, 0]

    def segment(self, k):
        colour = BERRY if self.A[k] == 1 else LIME
        square = Square(self.size * 0.92, fill_color=colour, fill_opacity=1,
                        stroke_width=0).move_to(self.center(k))
        digit = label(str(self.A[k]), self.size * 0.55, "#FFFFFF", "BOLD").move_to(square)
        return VGroup(square, digit)

    def segments(self):
        return VGroup(*[self.segment(k) for k in range(1, self.n + 1)])

    def indices(self):
        return VGroup(*[label(str(k), self.size * 0.36, INK).move_to(self.center(k))
                        .shift(UP * self.size * 0.75) for k in range(1, self.n + 1)])

    def bracket(self, l, r, colour=SOLD, below=True, text=None):
        """A bar under segments l..r (over them with below=False), captioned."""
        y = self.top - self.size * (1.18 if below else -0.12)
        bar = Line([self.border_x(l - 1) + 0.04, y, 0], [self.border_x(r) - 0.04, y, 0],
                   stroke_color=colour, stroke_width=7)
        group = VGroup(bar)
        if text:
            group.add(label(text, 0.26, colour).next_to(bar, DOWN if below else UP, buff=0.06))
        return group

    def frame(self, l, r, colour=SOLD, width=4):
        return Rectangle(width=(r - l + 1) * self.size, height=self.size * 1.06,
                         stroke_color=colour, stroke_width=width).move_to(
            [(self.border_x(l - 1) + self.border_x(r)) / 2, self.top - self.size / 2, 0])

    def dim(self, k):
        return Square(self.size * 0.92, fill_color="#FFFFFF", fill_opacity=0.7,
                      stroke_width=0).move_to(self.center(k))


class WalkDrawing:
    """The prefix balance P[0..N] as a +-1 walk; point j sits under border j."""

    def __init__(self, P, stick, zero_y, unit):
        self.P, self.stick, self.zero_y, self.unit = P, stick, zero_y, unit
        self.low, self.high = min(P), max(P)

    def point(self, j):
        return [self.stick.border_x(j), self.zero_y + self.P[j] * self.unit, 0]

    def level_y(self, v):
        return self.zero_y + v * self.unit

    def grid(self):
        """One faint line per height, labelled on the left."""
        lines = VGroup()
        x0, x1 = self.stick.border_x(0) - 0.15, self.stick.border_x(self.stick.n) + 0.15
        for v in range(self.low, self.high + 1):
            lines.add(Line([x0, self.level_y(v), 0], [x1, self.level_y(v), 0],
                           stroke_color=INK, stroke_opacity=0.12 if v else 0.35,
                           stroke_width=1))
            lines.add(label(str(v), 0.24).next_to([x0, self.level_y(v), 0], LEFT, buff=0.1))
        lines.add(label("P", 0.3, INK, "BOLD").next_to(
            [x0, self.level_y(self.high), 0], LEFT, buff=0.42))
        return lines

    def step(self, k):
        """The move made by segment k, from P[k-1] to P[k]."""
        colour = BERRY if self.P[k] > self.P[k - 1] else LIME
        return Line(self.point(k - 1), self.point(k), stroke_color=colour, stroke_width=4)

    def steps(self):
        return VGroup(*[self.step(k) for k in range(1, self.stick.n + 1)])

    def dot(self, j, colour=INK, radius=0.06):
        return Dot(self.point(j), radius=radius, color=colour)

    def dots(self):
        return VGroup(*[self.dot(j) for j in range(self.stick.n + 1)])

    def level_from(self, j, to_j, colour=GREEDY):
        """A dashed line at height P[j] running to the border of to_j."""
        y = self.point(j)[1]
        return DashedLine([self.stick.border_x(j), y, 0], [self.stick.border_x(to_j), y, 0],
                          stroke_color=colour, stroke_width=2, dash_length=0.07)


class ValueGrid:
    """A table of small cells keyed by (row, column), drawn row-major from
    `top_left`; only the keys in `cells` exist, so triangles come for free."""

    def __init__(self, cells, top_left, size, rows, columns):
        self.size, self.top_left = size, top_left
        self.rows, self.columns = list(rows), list(columns)
        self.keys = set(cells)

    def center(self, key):
        r, c = key
        return [self.top_left[0] + (self.columns.index(c) + 0.5) * self.size,
                self.top_left[1] - (self.rows.index(r) + 0.5) * self.size, 0]

    def box(self, key, fill=FAINT, opacity=1.0, stroke=INK, stroke_opacity=0.25, width=1):
        return Square(self.size, fill_color=fill, fill_opacity=opacity, stroke_color=stroke,
                      stroke_opacity=stroke_opacity, stroke_width=width).move_to(self.center(key))

    def empty(self):
        return VGroup(*[self.box(key, "#FFFFFF") for key in sorted(self.keys)])

    def value(self, key, text, colour=INK, scale=None):
        return label(text, scale or self.size * 0.62, colour).move_to(self.center(key))

    def filled(self, key, text, fill=FAINT, colour=INK):
        return VGroup(self.box(key, fill), self.value(key, text, colour))

    def headers(self, row_name, column_name):
        group = VGroup()
        for r in self.rows:
            group.add(label(str(r), self.size * 0.5).next_to(
                self.center((r, self.columns[0])), LEFT, buff=self.size * 0.55))
        for c in self.columns:
            group.add(label(str(c), self.size * 0.5).next_to(
                self.center((self.rows[0], c)), UP, buff=self.size * 0.55))
        corner = f"{row_name} ↓   {column_name} →" if column_name else f"{row_name} ↓"
        group.add(label(corner, self.size * 0.6, INK, "BOLD")
                  .next_to([self.top_left[0], self.top_left[1] + self.size * 1.1, 0],
                           UP, buff=0).align_to([self.top_left[0] - self.size, 0, 0], LEFT))
        return group

    def highlight(self, key, colour=GREEDY, width=4):
        return Square(self.size, stroke_color=colour, stroke_width=width,
                      fill_opacity=0).move_to(self.center(key))


def legend_box(width, height, center):
    return RoundedRectangle(width=width, height=height, corner_radius=0.08,
                            stroke_color=SOLD, stroke_width=1, fill_color=SOLD,
                            fill_opacity=0.04).move_to(center)
