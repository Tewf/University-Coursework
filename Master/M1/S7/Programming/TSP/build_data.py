"""Writes the data the TSP page draws: the solver's own tours on three generated instances.

Run from the repository root, after `bash Master/M1/S7/Programming/Project-TSPSolver/build-TSPsolver.sh`:
    python3 Master/M1/S7/Programming/TSP/build_data.py

Reads, inside Project-TSPSolver/:
  evaluation/instances/<name>.tsp   the generated EUC_2D instances (coordinates on a 1000 x 1000 square)
  evaluation/results/generated.csv  the evaluation's lengths, which every length written here must equal
  build/TSPsolver, build/TSPgraph   the solver and the graph writer the viewer reads
Writes, beside this script:
  tours.json                        per instance: its coordinates, the tours the viewer opens, and per method
                                    the city order and the length the solver printed
  viewer/<name>.json                the instance as TSPgraph writes it, for the embedded tour viewer
  viewer/<name>-<method>.tour       the tour as TSPsolver writes it, for the same viewer
Standard library only. The instances are random points made with the course's generator; they are not TSPLIB's,
whose instances are not redistributed.
"""
import csv
import json
import re
import subprocess
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parent / "Project-TSPSolver"
INSTANCES = PROJECT / "evaluation" / "instances"
SOLVER = PROJECT / "build" / "TSPsolver"
GRAPH = PROJECT / "build" / "TSPgraph"
EXACT = "held-karp"
HEURISTICS = ["furthest-pair-insertion", "greedy-edge", "nearest-neighbour", "random", "trivial"]
# name -> the tours the viewer opens it with; none keeps it out of the viewer, since 1000 cities would make a graph
# file of half a million weights, and a few tours over 200 cities already fill its drawing
DRAWN = {"small-24-0": [EXACT, "furthest-pair-insertion", "greedy-edge", "nearest-neighbour"],
         "large-200-0": ["furthest-pair-insertion", "nearest-neighbour"],
         "large-1000-0": []}
PRINTED_LENGTH = re.compile(r"tour length (\d+)")


def coordinates(path):
    """The cities of an EUC_2D .tsp, as [x, y] in file order."""
    points, reading = [], False
    for line in path.read_text().splitlines():
        word = line.strip()
        if word.startswith("NODE_COORD_SECTION"):
            reading = True
        elif word == "EOF":
            break
        elif reading and word:
            _, x, y = word.split()
            points.append([float(x), float(y)])
    return points


def tour_order(text):
    """The cities of a .tour, counted from 0."""
    lines = [line.strip() for line in text.splitlines()]
    start = lines.index("TOUR_SECTION") + 1
    order = []
    for word in lines[start:]:
        if word in ("-1", "EOF"):
            break
        if word:
            order.append(int(word) - 1)
    return order


def evaluated_lengths():
    """(instance, method) -> the length the evaluation measured."""
    with open(PROJECT / "evaluation" / "results" / "generated.csv", newline="") as handle:
        return {(row["instance"], row["method"]): int(row["length"]) for row in csv.DictReader(handle)}


def main():
    if not SOLVER.exists() or not GRAPH.exists():
        raise SystemExit("build the solver first: bash Master/M1/S7/Programming/Project-TSPSolver/build-TSPsolver.sh")
    measured = evaluated_lengths()
    viewer = HERE / "viewer"
    viewer.mkdir(exist_ok=True)
    data = {"instances": []}
    for stale in viewer.glob("*"):
        stale.unlink()
    for name, for_viewer in DRAWN.items():
        instance = INSTANCES / f"{name}.tsp"
        points = coordinates(instance)
        methods = ([EXACT] if len(points) <= 24 else []) + HEURISTICS
        entry = {"name": name, "cities": len(points), "points": points, "viewer": for_viewer, "tours": {}}
        with tempfile.TemporaryDirectory() as folder:
            for method in methods:
                tour_file = Path(folder) / f"{name}-{method}.tour"
                run = subprocess.run([str(SOLVER), str(instance), str(tour_file), "-m", method],
                                     check=True, capture_output=True, text=True)
                length = int(PRINTED_LENGTH.search(run.stdout).group(1))
                if measured.get((name, method)) != length:
                    raise SystemExit(f"{name} {method}: solver printed {length}, "
                                     f"generated.csv holds {measured.get((name, method))}")
                text = tour_file.read_text()
                entry["tours"][method] = {"length": length, "order": tour_order(text)}
                if method in for_viewer:
                    (viewer / tour_file.name).write_text(text)
        if for_viewer:
            subprocess.run([str(GRAPH), str(instance), str(viewer / f"{name}.json")], check=True, capture_output=True)
        data["instances"].append(entry)
        print(f"{name}: {len(points)} cities, " + ", ".join(f"{m} {t['length']}" for m, t in entry["tours"].items()))
    (HERE / "tours.json").write_text(json.dumps(data, separators=(",", ":")) + "\n")


if __name__ == "__main__":
    main()
