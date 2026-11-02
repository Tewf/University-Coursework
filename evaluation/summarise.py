"""Turns the evaluation's CSVs into what section 4 of the report reads.

Run from the project root after evaluation/run.sh:  python3 evaluation/summarise.py
Reads results/provided.csv, results/generated.csv and optima.csv; writes into
results/figures/:
  time-<method>.dat        n, mean seconds of one solve over the generated instances of size n
  gap-<method>.dat         n, mean gap above Held-Karp's optimum, in %, on the small generated instances
  provided-gaps.tex        a tabular, one row per provided instance: n, then each method's gap above the
                           published optimum, in %
  tour-<instance>-<method>.dat  the tour's cities as x y, closed, for the drawn tours
and prints the figures the text quotes, each with what it is computed from.
Standard library only. Generated with Claude Code (Anthropic) on 2026-11-02. DALIA D3, see the report.
"""
import csv
import statistics
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RESULTS = ROOT / "evaluation" / "results"
FIGURES = RESULTS / "figures"
METHODS = ["held-karp", "furthest-pair-insertion", "greedy-edge", "nearest-neighbour", "random", "trivial"]
DRAWN_INSTANCE = ROOT / "solution" / "TSP-instances" / "coord" / "berlin52.tsp"
DRAWN_METHODS = ["furthest-pair-insertion", "greedy-edge", "nearest-neighbour"]


def read_rows(name):
    with open(RESULTS / name, newline="") as handle:
        return list(csv.DictReader(handle))


def gap(length, optimum):
    return 100.0 * (length - optimum) / optimum


def write_dat(path, header, rows):
    with open(path, "w") as handle:
        handle.write(header + "\n")
        for row in rows:
            handle.write(" ".join(f"{value:.6g}" if isinstance(value, float) else str(value) for value in row) + "\n")


def generated_figures(rows):
    times = defaultdict(list)            # (method, n) -> seconds
    optimum = {}                         # instance -> Held-Karp's length
    for row in rows:
        times[(row["method"], int(row["cities"]))].append(float(row["seconds"]))
        if row["method"] == "held-karp":
            optimum[row["instance"]] = int(row["length"])
    gaps = defaultdict(list)             # (method, n) -> gap in %
    for row in rows:
        if row["instance"] in optimum:
            gaps[(row["method"], int(row["cities"]))].append(gap(int(row["length"]), optimum[row["instance"]]))
    for method in METHODS:
        sizes = sorted(n for (m, n) in times if m == method)
        write_dat(FIGURES / f"time-{method}.dat", "n seconds",
                  [(n, statistics.mean(times[(method, n)])) for n in sizes])
        sizes = sorted(n for (m, n) in gaps if m == method)
        write_dat(FIGURES / f"gap-{method}.dat", "n gap",
                  [(n, statistics.mean(gaps[(method, n)])) for n in sizes])
    return times, gaps


def provided_table(rows, optima):
    by_instance = defaultdict(dict)
    cities = {}
    for row in rows:
        by_instance[row["instance"]][row["method"]] = gap(int(row["length"]), optima[row["instance"]])
        cities[row["instance"]] = int(row["cities"])
    lines = []
    for instance in sorted(by_instance, key=lambda name: (cities[name], name)):
        cells = [f"{by_instance[instance][m]:.1f}" if m in by_instance[instance] else "--" for m in METHODS]
        lines.append(f"{instance} & {cities[instance]} & " + " & ".join(cells) + r" \\")
    header = [r"\begin{tabular}{@{}lr rrrrrr@{}}", r"\toprule",
              r"Instance & $n$ & \texttt{held-karp} & \textbf{ours} & \texttt{greedy} & \texttt{nearest} & "
              r"\texttt{random} & \texttt{trivial} \\", r"\midrule"]
    footer = [r"\bottomrule", r"\end{tabular}"]
    (FIGURES / "provided-gaps.tex").write_text("\n".join(header + lines + footer) + "\n")
    return by_instance


def draw_tours():
    coordinates = []
    reading = False
    for line in DRAWN_INSTANCE.read_text().splitlines():
        if line.strip().startswith("NODE_COORD_SECTION"):
            reading = True
        elif line.strip() == "EOF":
            break
        elif reading and line.strip():
            _, x, y = line.split()
            coordinates.append((float(x), float(y)))
    with tempfile.TemporaryDirectory() as folder:
        for method in DRAWN_METHODS:
            tour_file = Path(folder) / f"{method}.tour"
            subprocess.run([str(ROOT / "build" / "TSPsolver"), str(DRAWN_INSTANCE), str(tour_file), "-m", method],
                           check=True, capture_output=True)
            lines = tour_file.read_text().splitlines()
            start = lines.index("TOUR_SECTION") + 1
            order = [int(word) - 1 for word in lines[start:] if word.strip() not in ("-1", "EOF", "")]
            order.append(order[0])
            write_dat(FIGURES / f"tour-{DRAWN_INSTANCE.stem}-{method}.dat", "x y",
                      [coordinates[city] for city in order])


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    optima = {row["instance"]: int(row["optimum"]) for row in read_rows("../optima.csv")}
    times, gaps = generated_figures(read_rows("generated.csv"))
    provided = provided_table(read_rows("provided.csv"), optima)
    draw_tours()

    print("provided instances, gap above the published optimum (%): median, worst, over", len(provided))
    for method in METHODS:
        values = [provided[i][method] for i in provided if method in provided[i]]
        print(f"  {method:25s} median {statistics.median(values):7.1f}  worst {max(values):7.1f}  on {len(values)}")
    print("small generated instances, gap above Held-Karp (%): mean over every size")
    for method in METHODS:
        values = [g for (m, n), gs in gaps.items() if m == method for g in gs]
        print(f"  {method:25s} mean {statistics.mean(values):6.1f}  worst {max(values):6.1f}  on {len(values)}")
    print("mean seconds of one solve, by size (generated instances)")
    for method in METHODS:
        sizes = sorted(n for (m, n) in times if m == method)
        print(f"  {method:25s} " + "  ".join(f"{n}:{statistics.mean(times[(method, n)]):.3g}" for n in sizes))


if __name__ == "__main__":
    main()
