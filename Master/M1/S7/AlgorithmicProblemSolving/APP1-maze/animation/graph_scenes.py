"""Chapters 3 and 4: the same maze as a graph, one vertex per cell and one
edge per door, filled by the same divisions; then A* searching that graph
with the Manhattan estimate.

    manim -qh graph_scenes.py GraphGeneration AStarSolving"""

from manim import (DOWN, LEFT, RIGHT, UP, Create, FadeIn, FadeOut, Integer, Scene,
                   VGroup, config)

from captions import Panel, caption, open_chapter
from drawing import DOOR, EXIT, INK, ROUTE, WALL, MazeDrawing, region_name
from maze_model import astar_trace, generate

config.background_color = "#FFFFFF"

WIDTH, HEIGHT, SEED = 9, 6, 17
START = (0, 0)
EXIT_CELL = (WIDTH - 1, HEIGHT - 1)
SETTLED = "#EF9A9A"


def centred_maze(maze):
    return MazeDrawing(maze, 0.62, LEFT * (WIDTH * 0.31) + UP * 1.55)


class GraphGeneration(Scene):
    """The graph output: as each division opens its door, an edge appears
    between two vertices; a corridor adds its forced edges in a row."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        drawing = centred_maze(maze)
        open_chapter(self, 3, "The other lead: the maze as a graph",
                     "One vertex per cell, holding its coordinates and the neighbours it "
                     "has a door to; a wall is simply an edge that is absent.")
        panel = Panel(self)
        self.play(FadeIn(drawing.cells().set_opacity(0.5)),
                  Create(drawing.all_walls(0.35)), FadeIn(drawing.vertices()),
                  panel.say(f"{WIDTH * HEIGHT} vertices and no edge yet. The same divisions "
                            "fill the graph: each Link(u, v) adds v to u's list and u to "
                            "v's.\nThe graph keeps the doors and forgets the divisions."),
                  run_time=1.2)
        self.wait(2.5)

        edges = 0
        for kind, node in maze.events:
            number = maze.number[node]
            if kind == "division":
                u, v = node.door_cells()
                edges += 1
                self.play(Create(drawing.edge(u, v)),
                          panel.say(f"Division {number}, region {region_name(node)}: "
                                    f"Link {u}-{v}, the one door in its wall.\n"
                                    f"Edges so far: {edges}."),
                          run_time=0.6)
                self.wait(0.5)
            else:
                (x0, y0), (x1, y1) = node.p, node.q
                cells = [(x, y) for y in range(y0, y1 + 1) for x in range(x0, x1 + 1)]
                lines = VGroup(*[drawing.edge(a, b) for a, b in zip(cells, cells[1:])])
                edges += len(cells) - 1
                self.play(Create(lines),
                          panel.say(f"Corridor {number}, region {region_name(node)}: "
                                    f"{len(cells) - 1} forced links, end to end.\n"
                                    f"Edges so far: {edges}."),
                          run_time=0.6)
                self.wait(0.4)
        self.play(panel.say(
            f"{WIDTH * HEIGHT} vertices, {edges} = n - 1 edges: a spanning tree of the grid "
            "graph, filled in O(n).\nAny graph algorithm applies to it as it stands, "
            "whether or not the tree of divisions was kept."))
        self.wait(3.5)


class AStarSolving(Scene):
    """A* on the graph: the vertex with the least g + h is settled, its
    neighbours relaxed through their doors, until the exit is settled."""

    def construct(self):
        maze = generate(WIDTH, HEIGHT, SEED)
        drawing = centred_maze(maze)
        open_chapter(self, 4, "The other lead: A* on the graph",
                     "Settle the vertex with the least f = g + h: g the doors walked, h the "
                     "Manhattan distance to the exit, which never overestimates.")
        panel = Panel(self)
        edges = VGroup(*[drawing.edge(*pair) for pair in map(tuple, maze.doors)])
        self.play(FadeIn(drawing.cells().set_opacity(0.5)),
                  Create(drawing.all_walls(0.35)), FadeIn(edges), FadeIn(drawing.vertices()),
                  FadeIn(VGroup(drawing.start_marker(START),
                                drawing.exit_marker(EXIT_CELL)).set_z_index(2)),
                  panel.say(f"Start {START}, exit {EXIT_CELL}. Manhattan h ignores the "
                            "walls, and in a spanning tree there is no rival route to "
                            "prune,\nonly dead ends: the estimate helps little."),
                  run_time=1.2)
        self.wait(2.5)

        settled, route = astar_trace(maze, START, EXIT_CELL)
        counter = Integer(0, color=INK).scale(0.55)
        row = VGroup(caption("vertices settled: ", 0.38), counter).arrange(RIGHT, buff=0.1)
        row.next_to(drawing.outer_wall(), DOWN, buff=0.25)
        self.add(row)
        for k, (cell, g, h) in enumerate(settled, start=1):
            pace = 0.55 if k <= 6 else 0.22
            counter.set_value(k)
            self.play(FadeIn(drawing.vertex(cell, fill_color=SETTLED, stroke_color=WALL)),
                      panel.say(f"Settle {cell}: g = {g}, h = {h}, f = {g + h}. Its "
                                "neighbours through a door get g + 1 and enter the queue.\n"
                                + ("Every vertex still has to be popped in order of f; a "
                                   "dead end is only abandoned once its f exceeds the "
                                   "exit's." if k > 6 else
                                   "The frontier is the set of vertices reached but not "
                                   "yet settled.")),
                      run_time=pace)
        self.play(Create(drawing.route_line(route).set_z_index(3)),
                  panel.say(f"Exit settled: {len(settled)} of {WIDTH * HEIGHT} vertices for "
                            f"a {len(route) - 1}-step route, read back along the parent "
                            "pointers.\nTime O(n) with a bucket queue, memory O(n) for g "
                            "and the parents; the estimate pruned almost nothing."),
                  run_time=1.5)
        self.wait(4)
