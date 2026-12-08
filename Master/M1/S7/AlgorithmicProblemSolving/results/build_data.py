"""Writes results.json, which the course page draws: each APP's own benchmark, and one maze and one board drawn.

Run from the repository root, in an environment with networkx (APP4's Christofides needs it):
    python Master/M1/S7/AlgorithmicProblemSolving/results/build_data.py

For each APP it runs that project's `benchmark.py` as it stands, unchanged, and keeps the rows of the tables it
prints, as numbers; nothing is recomputed here, so the page shows what the report shows. Timings depend on the
machine; counts, lengths and ratios depend on the seeds only. Beside those tables:
  app1.maze   a 24 x 24 maze from APP1's generator, its doors and the one route to the far corner
  app4.board  the first board of APP4's benchmark (seed 2025, 100 holes) and the four orders over it
Standard library, plus whatever the APPs import.
"""
import json
import random
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
COURSE = HERE.parent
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
    main()
