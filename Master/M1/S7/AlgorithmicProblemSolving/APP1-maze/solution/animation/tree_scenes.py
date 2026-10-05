"""Chapters 1 and 2: the binary tree of divisions being built, node by node,
with what each node stores; then the same tree walked to find the route, side
by side with what that walk looks like on the maze.

    manim -qh tree_scenes.py TreeGeneration TreeSolving"""

from manim import (BLACK, DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut,
                   ReplacementTransform, Scene, VGroup, config)

from captions import Panel, caption, open_chapter
from drawing import DOOR, EXIT, ROUTE, MazeDrawing, TreeDrawing, node_record, region_name
from maze_model import generate, tree_trace

config.background_color = "#FFFFFF"

WIDTH, HEIGHT, SEED = 9, 6, 17
START = (0, 0)
EXIT_CELL = (WIDTH - 1, HEIGHT - 1)
MAZE_CORNER = LEFT * 6.8 + UP * 2.1
TREE_TOP = RIGHT * 2.85 + UP * 2.55


def layout(maze):
    return (MazeDrawing(maze, 0.58, MAZE_CORNER),
            TreeDrawing(maze, TREE_TOP, 5.5, 0.85))


class TreeGeneration(Scene):
    """Divide, replayed: each division draws a wall and opens a door on the
    maze, and adds one node to the tree with t, j, i written beside it."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        drawing, tree = layout(maze)
        open_chapter(self, 1, "The binary approach: generation",
                     "Divide(p, q): cut the region with a full wall, open one door, "
                     "recurse on both halves. Each call is one node of a binary tree.")
        panel = Panel(self)
        self.play(FadeIn(drawing.cells()), Create(drawing.outer_wall()),
                  panel.say("A node stores its region (two corners p, q), the axis t it "
                            "cut, the wall position j, the door position i,\nand its two "
                            "children. A leaf is a corridor and stores only its corners."),
                  run_time=1.2)
        self.wait(2.5)

        parent_of = {}
        for kind, node in maze.events:
            number = maze.number[node]
            for child in (node.left, node.right):
                if child is not None:
                    parent_of[child] = node
            parent = parent_of.get(node)
            edge = [Create(tree.edge(parent, node))] if parent else []
            pace = 1.0 if number <= 4 else 0.7
            if kind == "corridor":
                glow = drawing.region_rect(node, stroke_color=DOOR, stroke_width=3,
                                           fill_color=DOOR, fill_opacity=0.18)
                self.play(FadeIn(glow), FadeIn(tree.mark(node)),
                          FadeIn(tree.label(node, number)), *edge,
                          panel.say(node_record(node, number)), run_time=pace * 0.6)
                self.wait(pace * 0.9)
                self.play(FadeOut(glow), run_time=pace * 0.25)
                continue
            full, kept, door = drawing.wall_pieces(node)
            glow = drawing.region_rect(node, stroke_color=ROUTE, stroke_width=2.5,
                                       fill_color=ROUTE, fill_opacity=0.08)
            self.play(FadeIn(glow), panel.say(node_record(node, number)),
                      run_time=pace * 0.5)
            self.play(Create(full), FadeIn(tree.mark(node)),
                      FadeIn(tree.label(node, number)), *edge, run_time=pace * 0.7)
            self.play(ReplacementTransform(full, VGroup(*kept)), FadeIn(door),
                      run_time=pace * 0.5)
            self.wait(pace * 0.8)
            self.play(FadeOut(glow), run_time=pace * 0.25)

        n = WIDTH * HEIGHT
        self.play(panel.say(
            f"{len(maze.divisions)} divisions and {len(maze.leaves)} corridors: "
            f"{2 * len(maze.leaves) - 1} nodes describe the whole maze.\n"
            f"{n} cells, {n - 1} doors: a spanning tree of the grid, one route between "
            "any two cells. Generation costs one step per node: O(n)."))
        self.wait(3.5)


class TreeSolving(Scene):
    """Route(root, start, exit), replayed on the tree and on the maze at once:
    descend while both endpoints are on one side, fix the door where they
    part, read each corridor in one step."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        drawing, tree = layout(maze)
        open_chapter(self, 2, "The binary approach: solving",
                     "Route(R, a, b): descend while a and b lie on the same side of R; "
                     "the first node that separates them puts its door on the route.")
        panel = Panel(self)
        self.play(FadeIn(drawing.cells()), Create(drawing.all_walls().set_z_index(1)),
                  FadeIn(VGroup(drawing.start_marker(START),
                                drawing.exit_marker(EXIT_CELL)).set_z_index(2)),
                  FadeIn(tree.whole(maze)),
                  panel.say(f"Start a = {START}, exit b = {EXIT_CELL}. Which side of a "
                            "node a cell lies on is a comparison of its coordinates with "
                            "the left child's rectangle:\nno cell of the maze is read, "
                            "only the tree."),
                  run_time=1.2)
        self.wait(2.5)

        events, route = tree_trace(maze, START, EXIT_CELL)
        entered = 0
        focus = None
        for event in events:
            kind, node = event[0], event[1]
            number = maze.number[node]
            mark = tree.marks[node]
            if kind == "enter":
                entered += 1
                a, b = event[2], event[3]
                box = drawing.region_rect(node, stroke_color=ROUTE, stroke_width=3)
                anims = [mark.animate.set_fill(ROUTE, opacity=0.55),
                         panel.say(f"Enter node {number}, region {region_name(node)}, "
                                   f"looking for the route from {a} to {b}.\n"
                                   f"Nodes entered so far: {entered}.")]
                anims.append(Create(box) if focus is None else ReplacementTransform(focus, box))
                focus = box
                self.play(*anims, run_time=0.6)
                self.wait(0.5)
            elif kind == "discard":
                shade = drawing.region_rect(node, fill_color=BLACK, fill_opacity=0.18,
                                            stroke_width=0)
                self.play(FadeIn(shade), mark.animate.set_fill(BLACK, opacity=0.3),
                          panel.say(f"Both endpoints lie on the other side of the wall: "
                                    f"the half {region_name(node)} is never entered,\n"
                                    "and neither is anything below it in the tree."),
                          run_time=0.5)
                self.wait(0.7)
            elif kind == "door":
                u, v = node.door_cells()
                self.play(FadeIn(drawing.door_marker(node).set_z_index(2)),
                          mark.animate.set_stroke(EXIT, width=4),
                          panel.say(f"Node {number} separates them: its door {u}-{v} is "
                                    "on the route (the only edge between the two halves).\n"
                                    f"Recurse: the route to {u} in one half, then from {v} "
                                    "in the other."),
                          run_time=0.5)
                self.wait(0.9)
            elif kind == "corridor":
                cells = event[2]
                run = VGroup(*[drawing.cell_square(c, fill_color="#90CAF9", fill_opacity=0.9,
                                                   stroke_width=0) for c in cells])
                self.play(FadeIn(run), mark.animate.set_fill(DOOR, opacity=0.8),
                          panel.say(f"A corridor: the run from {cells[0]} to {cells[-1]}, "
                                    f"{len(cells)} cells, returned in one step."),
                          run_time=0.5)
                self.wait(0.6)
        self.play(FadeOut(focus), Create(drawing.route_line(route).set_z_index(3)),
                  panel.say(f"The route: {len(route) - 1} steps, {len(route)} cells, "
                            f"found by entering {entered} of the {2 * len(maze.leaves) - 1} "
                            "nodes.\nThe first door took one descent, O(depth); the whole "
                            "route touched every node whose region it crosses."),
                  run_time=1.5)
        self.wait(4)
