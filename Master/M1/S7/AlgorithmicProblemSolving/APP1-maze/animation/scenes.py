"""The two scenes of the film: how recursive division builds a maze and its
binary tree at once, and how A* on the graph compares with the descent of that
tree when the same route is asked for.

    manim -qm scenes.py Generation Solving

Every step is replayed from the records in maze_model.py: the walls appear in
the order Divide drew them, the cells light up in the order A* settled them,
and the tree is walked as Route walked it."""

from manim import (DOWN, LEFT, RIGHT, UP, BLACK, Create, FadeIn, FadeOut, Integer,
                   LaggedStart, ReplacementTransform, Scene, Text, VGroup,
                   ValueTracker, config, Write)

from drawing import CELL, DOOR, EXIT, INK, ROUTE, MazeDrawing, TreeDrawing
from maze_model import astar_trace, generate, tree_trace

config.background_color = "#FFFFFF"

WIDTH, HEIGHT, SEED = 12, 8, 6
START = (0, 0)
EXIT_CELL = (WIDTH - 1, HEIGHT - 1)


def caption(text, size=0.5):
    return Text(text, color=INK).scale(size)


class Generation(Scene):
    """Recursive division, one wall at a time, with the tree of divisions
    growing on the right as each node is created."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        drawing = MazeDrawing(maze, 0.5, LEFT * 6.7 + UP * 2.3)
        tree = TreeDrawing(maze, RIGHT * 3.6 + UP * 2.5, 6.0, 0.46)

        title = caption("Generation by recursive division", 0.7).to_edge(UP, buff=0.3)
        rule = caption("cut a region with a full wall, leave one door, repeat on both halves", 0.4)
        rule.next_to(title, DOWN, buff=0.15)
        self.play(Write(title), FadeIn(rule))
        self.play(FadeIn(drawing.cells()), Create(drawing.outer_wall()))

        status = caption("", 0.42).to_edge(DOWN, buff=0.5)
        self.add(status)
        doors = 0

        def show(node, parent, order):
            nonlocal doors
            pace = 1.0 if order < 4 else 0.55
            edge = [Create(tree.edge(parent, node), run_time=pace * 0.4)] if parent else []
            if node.is_leaf:
                cells = (node.q[0] - node.p[0] + 1) * (node.q[1] - node.p[1] + 1)
                doors += cells - 1
                glow = drawing.region_rect(node, stroke_color=DOOR, stroke_width=3,
                                           fill_color=DOOR, fill_opacity=0.18)
                status.become(caption(f"a corridor: its {cells - 1} doors are forced",
                                      0.42).to_edge(DOWN, buff=0.5))
                self.play(FadeIn(glow), FadeIn(tree.mark(node)), *edge, run_time=pace * 0.35)
                self.play(FadeOut(glow), run_time=pace * 0.25)
                return
            full, kept, door = drawing.wall_pieces(node)
            glow = drawing.region_rect(node, stroke_color=ROUTE, stroke_width=2.5,
                                       fill_color=ROUTE, fill_opacity=0.08)
            axis = "vertical" if node.axis == 0 else "horizontal"
            doors += 1
            number = maze.divisions.index(node) + 1
            status.become(caption(f"division {number}: a {axis} wall, one door",
                                  0.42).to_edge(DOWN, buff=0.5))
            self.play(FadeIn(glow), run_time=pace * 0.3)
            self.play(Create(full), FadeIn(tree.mark(node)), *edge, run_time=pace * 0.5)
            self.play(ReplacementTransform(full, VGroup(*kept)), FadeIn(door),
                      run_time=pace * 0.4)
            self.play(FadeOut(glow), run_time=pace * 0.2)

        def walk(node, parent, counter):
            show(node, parent, counter[0])
            counter[0] += 1
            if not node.is_leaf:
                walk(node.left, node, counter)
                walk(node.right, node, counter)

        walk(maze.root, None, [0])

        n = WIDTH * HEIGHT
        summary = caption(
            f"{len(maze.divisions)} divisions, {len(maze.leaves)} corridors:"
            f" {doors} = n - 1 doors, one route between any two cells", 0.42)
        self.play(status.animate.become(summary.to_edge(DOWN, buff=0.5)))
        self.wait(2)


class Solving(Scene):
    """The same maze twice: A* settling cells on the left, the tree of
    divisions being descended on the right, both ending on the same route."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        left = MazeDrawing(maze, 0.46, LEFT * 6.6 + UP * 1.9)
        right = MazeDrawing(maze, 0.46, RIGHT * 0.9 + UP * 1.9)

        title = caption("Solving: from the start to the exit", 0.7).to_edge(UP, buff=0.3)
        self.play(Write(title))
        for drawing, label in ((left, "A* on the graph, Manhattan estimate"),
                               (right, "the tree of divisions, by lowest common ancestor")):
            head = caption(label, 0.4).next_to(drawing.outer_wall(), UP, buff=0.15)
            walls = drawing.all_walls().set_z_index(1)
            markers = VGroup(drawing.start_marker(START),
                             drawing.exit_marker(EXIT_CELL)).set_z_index(2)
            self.play(FadeIn(drawing.cells()), Create(walls), FadeIn(head),
                      FadeIn(markers), run_time=1.0)

        settled, route = astar_trace(maze, START, EXIT_CELL)
        events, tree_route = tree_trace(maze, START, EXIT_CELL)
        assert route == tree_route

        # A*: cells light up in the order they are settled, the counter following.
        count = ValueTracker(0)
        counter = Integer(0, color=INK).scale(0.6)
        counter.add_updater(lambda m: m.set_value(int(round(count.get_value()))))
        legend = caption("cells settled: ", 0.42)
        row = VGroup(legend, counter).arrange(RIGHT, buff=0.1)
        row.next_to(left.outer_wall(), DOWN, buff=0.3)
        self.add(row)
        squares = [left.cell_square(c, fill_color="#EF9A9A", fill_opacity=0.85,
                                    stroke_width=0) for c in settled]
        self.play(LaggedStart(*[FadeIn(s) for s in squares], lag_ratio=1.0,
                              run_time=7.0),
                  count.animate.set_value(len(settled)), run_time=7.0)
        counter.clear_updaters()
        counter.set_value(len(settled))
        self.play(Create(left.route_line(route).set_z_index(3)), run_time=1.5)

        # The tree: regions entered, halves discarded, doors fixed, corridors read.
        entered = 0
        tally = Integer(0, color=INK).scale(0.6)
        tally_legend = caption("tree nodes entered: ", 0.42)
        tally_row = VGroup(tally_legend, tally).arrange(RIGHT, buff=0.1)
        tally_row.next_to(right.outer_wall(), DOWN, buff=0.3)
        self.add(tally_row)
        focus = None
        for event in events:
            kind, node = event[0], event[1]
            if kind == "enter":
                entered += 1
                tally.set_value(entered)
                box = right.region_rect(node, stroke_color=ROUTE, stroke_width=3)
                if focus is None:
                    self.play(Create(box), run_time=0.35)
                else:
                    self.play(ReplacementTransform(focus, box), run_time=0.3)
                focus = box
            elif kind == "discard":
                shade = right.region_rect(node, fill_color=BLACK, fill_opacity=0.18,
                                          stroke_width=0)
                self.play(FadeIn(shade), run_time=0.25)
            elif kind == "door":
                self.play(FadeIn(right.door_marker(node).set_z_index(2)), run_time=0.3)
            elif kind == "corridor":
                run = VGroup(*[right.cell_square(c, fill_color="#90CAF9",
                                                 fill_opacity=0.9, stroke_width=0)
                               for c in event[2]])
                self.play(FadeIn(run), run_time=0.3)
        self.play(FadeOut(focus), Create(right.route_line(route).set_z_index(3)),
                  run_time=1.5)

        closing = caption(
            f"the same {len(route) - 1}-step route: {len(settled)} cells settled"
            f" against {entered} tree nodes entered", 0.42).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(closing))
        self.wait(2.5)
