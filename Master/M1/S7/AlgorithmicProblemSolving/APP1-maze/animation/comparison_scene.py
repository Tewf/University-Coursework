"""Chapter 5: both solvers on the same maze at the same time, A* settling
cells on the left while the tree is descended on the right.

    manim -qh comparison_scene.py SideBySide"""

from manim import (BLACK, DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Integer,
                   ReplacementTransform, Scene, VGroup, config)

from captions import Panel, caption, open_chapter
from drawing import DOOR, INK, ROUTE, MazeDrawing
from maze_model import astar_trace, generate, tree_trace

config.background_color = "#FFFFFF"

WIDTH, HEIGHT, SEED = 9, 6, 17
START = (0, 0)
EXIT_CELL = (WIDTH - 1, HEIGHT - 1)
SETTLED = "#EF9A9A"
CORRIDOR = "#90CAF9"


class SideBySide(Scene):
    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        left = MazeDrawing(maze, 0.55, LEFT * 6.5 + UP * 1.55)
        right = MazeDrawing(maze, 0.55, RIGHT * 1.55 + UP * 1.55)
        open_chapter(self, 5, "Both, side by side",
                     "The same maze, the same start and exit, the same unique route; "
                     "what differs is how much of the maze each solver looks at.")
        panel = Panel(self)
        heads = []
        for drawing, label in ((left, "A* on the graph"),
                               (right, "the tree of divisions")):
            heads.append(caption(label, 0.4).next_to(drawing.outer_wall(), UP, buff=0.12))
            self.play(FadeIn(drawing.cells()), Create(drawing.all_walls().set_z_index(1)),
                      FadeIn(heads[-1]),
                      FadeIn(VGroup(drawing.start_marker(START),
                                    drawing.exit_marker(EXIT_CELL)).set_z_index(2)),
                      run_time=0.8)

        settled, route = astar_trace(maze, START, EXIT_CELL)
        events, tree_route = tree_trace(maze, START, EXIT_CELL)
        assert route == tree_route

        cells_count = Integer(0, color=INK).scale(0.55)
        nodes_count = Integer(0, color=INK).scale(0.55)
        for drawing, legend, number in ((left, "cells settled: ", cells_count),
                                        (right, "tree nodes entered: ", nodes_count)):
            row = VGroup(caption(legend, 0.38), number).arrange(RIGHT, buff=0.1)
            self.add(row.next_to(drawing.outer_wall(), DOWN, buff=0.22))
        self.play(panel.say("Left: one cell per step, in the order A* settles them. "
                            "Right: one tree event per step, entering a node, discarding "
                            "a half,\nfixing a door or reading a corridor. Both run at the "
                            "same pace."))
        self.wait(1.5)

        entered = 0
        focus = None
        queue = list(events)
        for k, (cell, _, _) in enumerate(settled, start=1):
            cells_count.set_value(k)
            anims = [FadeIn(left.cell_square(cell, fill_color=SETTLED, fill_opacity=0.85,
                                             stroke_width=0))]
            if queue:
                event = queue.pop(0)
                kind, node = event[0], event[1]
                if kind == "enter":
                    entered += 1
                    nodes_count.set_value(entered)
                    box = right.region_rect(node, stroke_color=ROUTE, stroke_width=3)
                    anims.append(Create(box) if focus is None
                                 else ReplacementTransform(focus, box))
                    focus = box
                elif kind == "discard":
                    anims.append(FadeIn(right.region_rect(node, fill_color=BLACK,
                                                          fill_opacity=0.18, stroke_width=0)))
                elif kind == "door":
                    anims.append(FadeIn(right.door_marker(node).set_z_index(2)))
                else:
                    anims.append(FadeIn(VGroup(*[right.cell_square(c, fill_color=CORRIDOR,
                                                                   fill_opacity=0.9,
                                                                   stroke_width=0)
                                                 for c in event[2]])))
                if not queue:
                    anims.append(Create(right.route_line(route).set_z_index(3)))
                    anims.append(FadeOut(focus))
            self.play(*anims, run_time=0.28)
        self.play(Create(left.route_line(route).set_z_index(3)),
                  panel.say(f"Same {len(route) - 1}-step route. A* settled {len(settled)} "
                            f"of {WIDTH * HEIGHT} cells; the tree entered {entered} nodes "
                            f"and never looked at a cell.\nThe tree is A* with a perfect "
                            "heuristic: what the graph search estimates, the tree knows, "
                            "having built the walls."),
                  run_time=1.5)
        self.wait(5)
