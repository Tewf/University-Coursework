"""Writes results.json, which the course page draws: each APP's own benchmark, and one maze and one board drawn.

Run from the repository root, in an environment with networkx (APP4's Christofides needs it):
    python Master/M1/S7/AlgorithmicProblemSolving/results/build_data.py

For each APP it runs that project's `benchmark.py` as it stands, unchanged, and keeps the rows of the tables it
prints, as numbers; nothing is recomputed here, so the page shows what the report shows. Timings depend on the
machine; counts, lengths and ratios depend on the seeds only. Beside those tables:
  app1.maze   a 24 x 24 maze from APP1's generator, its doors and the one route to the far corner
  app4.board  the first board of APP4's benchmark (seed 2025, 100 holes) and the four orders over it
It also writes traces.json, the steps the page lets a reader play, recorded by the films' own models:
  app1  for three mazes, the cells A* settles in order, and the events of the tree walk (Route), from
        APP1's animation/maze_model.py, the report's pseudocode transcribed
  app2  for the films' three sticks, every step of the iterative programme and of RecoverCuts, from
        APP2's animation-iterative/iterative_model.py
`python build_data.py traces` writes traces.json alone, without running the benchmarks.
Standard library, plus whatever the APPs import.
"""
import ast
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent
ANIMATION = {
    "app1": COURSE / "APP1-maze" / "solution" / "animation",
    "app2": COURSE / "APP2-candy-crush" / "solution" / "animation-iterative",
}
MAZES = [(9, 6, 17), (16, 10, 3), (24, 16, 7)]  # width, height, seed; the first is the film's
IMPLEMENTATION = {
    "app1": COURSE / "APP1-maze" / "solution" / "implementation" / "python",
    "app2": COURSE / "APP2-candy-crush" / "solution" / "implementation",
    "app3": COURSE / "APP3-scheduling" / "solution" / "implementation",
    "app4": COURSE / "APP4-hole-drilling" / "solution" / "implementation",
}
NUMBER = re.compile(r"^-?\d+(\.\d+)?(e-?\d+)?$")


def benchmark(app):
    """The stdout of the APP's benchmark.py, run in its own folder."""
    run = subprocess.run([sys.executable, "benchmark.py"], cwd=IMPLEMENTATION[app],
                         check=True, capture_output=True, text=True)
    return run.stdout


def cell(text):
    text = text.strip()
    return float(text) if NUMBER.match(text) else text


def pipe_tables(text):
    """Every table printed as `a | b | c` lines: a list of {header: value} lists, in print order."""
    tables, header = [], None
    for line in text.splitlines():
        if " | " not in line:
            header = None
            continue
        cells = [part.strip() for part in line.split("|")]
        if header is None:
            header = cells
            tables.append([])
        else:
            tables[-1].append(dict(zip(header, map(cell, cells))))
    return tables


def app1_table(text):
    """APP1 prints a fixed-width table: size, cells, steps, then cells examined by each search, then tree nodes."""
    keys = ["cells", "steps", "dijkstra", "tie_manhattan", "tie_euclidean", "astar_manhattan", "astar_euclidean",
            "tree_nodes"]
    rows = []
    for line in text.splitlines():
        match = re.match(r"^(\d+)x(\d+)\s+(.*)$", line)
        if match:
            rows.append({"side": int(match.group(1)), **dict(zip(keys, map(float, match.group(3).split())))})
    return rows


def drawn_maze():
    sys.path.insert(0, str(IMPLEMENTATION["app1"]))
    from cell import Cell
    from generator import generate_labyrinth
    from solver import Heuristic, HeuristicUse, solve_on_graph
    side, seed = 24, 7
    maze = generate_labyrinth(side, side, seed).graph
    doors = []
    for y in range(side):
        for x in range(side):
            here = Cell(x, y)
            for there in (Cell(x + 1, y), Cell(x, y + 1)):
                if maze.contains(there) and maze.has_door(here, there):
                    doors.append([x, y, there.x, there.y])
    route = solve_on_graph(maze, Cell(0, 0), Cell(side - 1, side - 1), Heuristic.NONE, HeuristicUse.TIE_BREAK)
    return {"side": side, "seed": seed, "doors": doors, "route": [[c.x, c.y] for c in route.cells]}


def drawn_board():
    sys.path.insert(0, str(IMPLEMENTATION["app4"]))
    import benchmark as app4
    from board import random_board, tour_length
    from tours import mst_lower_bound
    board = random_board(app4.LARGE_HOLES, random.Random(app4.SEED))
    orders = {name: order(board) for name, order in app4.ORDERS}
    return {"holes": [list(hole) for hole in board], "tree_bound": mst_lower_bound(board),
            "orders": {name: {"order": tour, "length": tour_length(board, tour)} for name, tour in orders.items()}}


def maze_race(width, height, seed):
    """One maze, its tree of divisions, and both solvers' traces from its top-left cell to its bottom-right one."""
    sys.path.insert(0, str(ANIMATION["app1"]))
    from maze_model import astar_trace, generate, tree_trace
    maze = generate(width, height, seed)
    start, exit_cell = (0, 0), (width - 1, height - 1)
    nodes = {}

    def number(node):
        if node not in nodes:
            nodes[node] = len(nodes)
        return nodes[node]

    def visit(node):
        number(node)
        if not node.is_leaf:
            visit(node.left)
            visit(node.right)
    visit(maze.root)
    settled, route = astar_trace(maze, start, exit_cell)
    events, tree_route = tree_trace(maze, start, exit_cell)
    assert route == tree_route, "both solvers must find the one route"
    tree_events = []
    for event in events:
        kind, node = event[0], number(event[1])
        tree_events.append([kind, node] + ([[list(c) for c in event[2]]] if kind == "corridor" else []))
    return {"width": width, "height": height, "seed": seed,
            "doors": sorted([list(a) + list(b) for a, b in map(sorted, map(tuple, maze.doors))]),
            "nodes": [[list(n.p), list(n.q), n.axis, n.wall, n.door] for n in nodes],
            "astar": [list(cell) for cell, _, _ in settled], "tree": tree_events,
            "route": [list(c) for c in route]}


def stick_runs():
    """Every step of the iterative programme and of RecoverCuts, on each stick the film plays."""
    sys.path.insert(0, str(ANIMATION["app2"]))
    from dataclasses import asdict
    from iterative_model import run
    # the sticks the film plays, read from its scene file without importing Manim
    scenes = ast.parse((ANIMATION["app2"] / "iterative_scenes.py").read_text())
    STICKS = next(ast.literal_eval(node.value) for node in scenes.body
                  if isinstance(node, ast.Assign) and getattr(node.targets[0], "id", "") == "STICKS")
    return [{"stick": stick, "dp": r.dp, "cut": r.cut, "cuts": r.cuts,
             "steps": [asdict(s) for s in r.steps], "back": [asdict(b) for b in r.back]}
            for stick, r in ((stick, run(stick)) for stick in STICKS)]


def traces():
    data = {"app1": [maze_race(*maze) for maze in MAZES], "app2": stick_runs()}
    (HERE / "traces.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")
    print("wrote", HERE / "traces.json")


def main():
    app1, app2, app3, app4 = (benchmark(app) for app in ("app1", "app2", "app3", "app4"))
    app2_tables, app3_tables, app4_tables = pipe_tables(app2), pipe_tables(app3), pipe_tables(app4)
    greedy_line = re.search(r"random N=(\d+), (\d+) sticks: greedy wrong on ([\d.]+)%, mean greedy/opt ([\d.]+), "
                            r"worst ([\d.]+)", app2)
    data = {
        "app1": {"sizes": app1_table(app1), "maze": drawn_maze()},
        "app2": {"cost": app2_tables[0], "greedy": app2_tables[1], "solvers": app2_tables[2],
                 "random_greedy": dict(zip(["length", "sticks", "wrong_percent", "mean_ratio", "worst_ratio"],
                                           map(float, greedy_line.groups())))},
        "app3": {"cost": app3_tables[0], "greedy": app3_tables[1], "family": app3_tables[2]},
        "app4": {"large": app4_tables[0], "small": app4_tables[1], "two_columns": app4_tables[2],
                 "doubling": app4_tables[3], "board": drawn_board()},
    }
    (HERE / "results.json").write_text(json.dumps(data, indent=1) + "\n")
    print("wrote", HERE / "results.json")


if __name__ == "__main__":
    if sys.argv[1:] != ["traces"]:
        main()
    traces()
