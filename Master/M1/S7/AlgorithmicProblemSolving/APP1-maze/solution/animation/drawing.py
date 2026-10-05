"""How a maze and its tree of divisions are placed on the Manim canvas.

One role: coordinates and mobjects, no animation. The palette is the report's
(preamble.tex): red for a wall, green for a door, orange for the exit, blue for
the route, so the film and the figures agree."""

from manim import (DOWN, LEFT, RIGHT, UP, WHITE, Circle, DashedLine, Line, Rectangle,
                   Square, Text, VGroup, VMobject)

AXIS_NAME = {0: "vertical wall, cuts x", 1: "horizontal wall, cuts y"}


def region_name(node):
    return f"({node.p[0]},{node.p[1]})-({node.q[0]},{node.q[1]})"


def node_record(node, number):
    """What the node stores, in words, for the record panel."""
    if node.is_leaf:
        cells = (node.q[0] - node.p[0] + 1) * (node.q[1] - node.p[1] + 1)
        return (f"Leaf {number}: a corridor, region {region_name(node)}\n"
                f"{cells} cells in a line, so its {cells - 1} doors are forced: "
                "nothing to draw, nothing to store but the two corners")
    cut, other = ("column", "row") if node.axis == 0 else ("row", "column")
    return (f"Node {number}: the division of region {region_name(node)}\n"
            f"t = {node.axis}  ({AXIS_NAME[node.axis]})     "
            f"j = {node.wall}  (wall between {cut} {node.wall} and {cut} {node.wall + 1})     "
            f"i = {node.door}  (door at {other} {node.door})\n"
            f"children: left = {region_name(node.left)}, right = {region_name(node.right)}")

WALL = "#C62828"
DOOR = "#2E7D32"
CELL = "#ECEFF1"
EXIT = "#E65100"
ROUTE = "#1F4E79"
INK = "#263238"


class MazeDrawing:
    """Places one maze with cells of `cell_size`, its top-left corner at `top_left`."""

    def __init__(self, maze, cell_size, top_left):
        self.maze = maze
        self.size = cell_size
        self.top_left = top_left

    def corner(self, x, y):
        """The top-left corner of cell (x, y); corners run to (width, height)."""
        return self.top_left + RIGHT * x * self.size + DOWN * y * self.size

    def center(self, cell):
        return self.corner(cell[0] + 0.5, cell[1] + 0.5)

    def cell_square(self, cell, **style):
        return Square(self.size, **style).move_to(self.center(cell))

    def cells(self):
        return VGroup(*[self.cell_square((x, y), fill_color=CELL, fill_opacity=1,
                                          stroke_color=INK, stroke_opacity=0.12,
                                          stroke_width=1)
                        for y in range(self.maze.height) for x in range(self.maze.width)])

    def region_rect(self, node, **style):
        (x0, y0), (x1, y1) = node.p, node.q
        rect = Rectangle(width=(x1 - x0 + 1) * self.size,
                         height=(y1 - y0 + 1) * self.size, **style)
        return rect.move_to(self.corner((x0 + x1 + 1) / 2, (y0 + y1 + 1) / 2))

    def outer_wall(self):
        return Rectangle(width=self.maze.width * self.size,
                         height=self.maze.height * self.size,
                         stroke_color=WALL, stroke_width=4).move_to(
            self.corner(self.maze.width / 2, self.maze.height / 2))

    def wall_pieces(self, node):
        """(full wall, [kept wall segments], door segment) of one division."""
        (x0, y0), (x1, y1) = node.p, node.q
        w, d = node.wall + 1, node.door
        if node.axis == 0:   # vertical wall, spans the rows of the region
            ends = (self.corner(w, y0), self.corner(w, y1 + 1))
            door = (self.corner(w, d), self.corner(w, d + 1))
        else:                # horizontal wall, spans the columns
            ends = (self.corner(x0, w), self.corner(x1 + 1, w))
            door = (self.corner(d, w), self.corner(d + 1, w))
        full = Line(*ends, stroke_color=WALL, stroke_width=4)
        kept = [Line(ends[0], door[0], stroke_color=WALL, stroke_width=4),
                Line(door[1], ends[1], stroke_color=WALL, stroke_width=4)]
        kept = [line for line in kept if line.get_length() > 1e-6]
        door_line = DashedLine(*door, stroke_color=DOOR, stroke_width=3,
                               dash_length=0.06)
        return full, kept, door_line

    def all_walls(self, opacity=1.0):
        walls = VGroup(self.outer_wall())
        for node in self.maze.divisions:
            _, kept, _ = self.wall_pieces(node)
            walls.add(*kept)
        return walls.set_stroke(opacity=opacity)

    def vertex(self, cell, **style):
        """The graph view: a cell is a vertex drawn at its centre."""
        base = dict(radius=self.size * 0.17, stroke_color=INK, stroke_width=1.5,
                    fill_color=WHITE, fill_opacity=1)
        base.update(style)
        return Circle(**base).move_to(self.center(cell))

    def vertices(self):
        return VGroup(*[self.vertex((x, y)) for y in range(self.maze.height)
                        for x in range(self.maze.width)])

    def edge(self, a, b):
        """The graph view: a door is an edge between two vertices."""
        return Line(self.center(a), self.center(b), stroke_color=DOOR, stroke_width=3.5)

    def door_marker(self, node):
        _, _, door = self.wall_pieces(node)
        return Line(door.get_start(), door.get_end(), stroke_color=EXIT, stroke_width=7)

    def route_line(self, cells):
        line = VMobject(stroke_color=ROUTE, stroke_width=4)
        line.set_points_as_corners([self.center(c) for c in cells])
        return line

    def start_marker(self, cell):
        return Circle(radius=self.size * 0.28, stroke_color=EXIT, fill_color=EXIT,
                      fill_opacity=0.8, stroke_width=2).move_to(self.center(cell))

    def exit_marker(self, cell):
        box = self.cell_square(cell, fill_color=EXIT, fill_opacity=0.75,
                               stroke_color=EXIT, stroke_width=2)
        label = Text("E", color=WHITE, weight="BOLD").scale(self.size * 0.6)
        return VGroup(box, label.move_to(box))


class TreeDrawing:
    """Lays the tree of divisions out with leaves in order along `width`, one
    row per depth, the root at `top`."""

    def __init__(self, maze, top, width, level_gap):
        self.maze = maze
        self.position = {}
        self.marks = {}
        self.leaf_rank = {}
        column = {}
        leaves = [0]

        def index(node):
            """A leaf takes the next column; an internal node sits between its children."""
            if node.is_leaf:
                column[node] = leaves[0]
                self.leaf_rank[node] = leaves[0]
                leaves[0] += 1
            else:
                column[node] = (index(node.left) + index(node.right)) / 2
            return column[node]

        index(maze.root)
        spacing = width / max(leaves[0] - 1, 1)
        left = top + LEFT * (width / 2)
        for node, x in column.items():
            self.position[node] = left + RIGHT * x * spacing + DOWN * node.depth * level_gap

    def mark(self, node):
        """The node's symbol; kept in `marks` so a scene can recolour it later."""
        if node.is_leaf:
            shape = Square(0.22, stroke_color=DOOR, fill_color=DOOR, fill_opacity=0.25,
                           stroke_width=1.5)
        else:
            shape = Circle(radius=0.13, stroke_color=INK, fill_color=WHITE,
                           fill_opacity=1, stroke_width=1.5)
        self.marks[node] = shape.move_to(self.position[node])
        return self.marks[node]

    def label(self, node, number):
        """What the node contains, next to it: t, j, i for a division, the
        corners for a corridor. Leaves alternate height so neighbours do not
        collide."""
        if node.is_leaf:
            text = Text(region_name(node), color=DOOR).scale(0.22)
            drop = 0.16 if self.leaf_rank[node] % 2 == 0 else 0.42
            return text.next_to(self.position[node], DOWN, buff=drop)
        text = Text(f"{number}: t={node.axis} j={node.wall} i={node.door}",
                    color=INK).scale(0.24)
        return text.next_to(self.position[node], RIGHT, buff=0.08).shift(UP * 0.12)

    def whole(self, maze):
        """Edges, marks and labels of the finished tree, drawn at once."""
        group = VGroup()
        for node in maze.number:
            if not node.is_leaf:
                group.add(self.edge(node, node.left), self.edge(node, node.right))
        for node, number in maze.number.items():
            group.add(self.mark(node), self.label(node, number))
        return group

    def edge(self, parent, child):
        return Line(self.position[parent], self.position[child],
                    stroke_color=INK, stroke_opacity=0.5, stroke_width=1.5)
