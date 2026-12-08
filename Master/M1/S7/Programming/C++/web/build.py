#!/usr/bin/env python3
"""Builds the data files of the C++ page, from the folder's own files only.

Run from the repository root (or from anywhere; paths come from this file's
place, not from the current directory):

    python3 Master/M1/S7/Programming/C++/web/build.py

Two outputs, both deterministic:

    web/graphs.json  the three graphs of TP4 and the searches find_path ran on
                     them, as the four programs of TP4-oop-graphs/solution/apps/
                     print them. The programs are compiled and run here, so the
                     page shows a recorded run of the handed-in code, not a
                     re-implementation of it.
    web/tests.json   the test cases of each practical's solution, counted from
                     the TEST( lines of solution/tests/ and the def test_ lines
                     of TP8's Python tests.

Python 3 standard library only. The compiler is invoked in a temporary
directory that is removed at the end, so nothing but the two JSON files is
written.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
SOLUTION = UNIT / "TP4-oop-graphs" / "solution"
WEB = UNIT / "web"

APPS = ["social-network", "tram-network", "geographic-map", "find-paths"]

# Short names for the bars, from the practicals' own titles on the page.
TP_LABELS = {
    "TP1-first-programs": "First programs",
    "TP2-without-objects": "Without objects",
    "TP3-custom-vectors": "The vector class",
    "TP4-oop-graphs": "Objects and graphs",
    "TP5-subsets": "Subsets and iterators",
    "TP6-templates": "Templates",
    "TP7-concurrency": "Concurrency",
    "TP8-interoperability": "Binding to Python",
}


def run_app(app: str, build_dir: Path) -> str:
    """Compiles one program of TP4's apps/ with the course's warning flags and
    returns its stdout. The binary lands in the temporary build directory."""
    binary = build_dir / app
    sources = sorted((SOLUTION / "src").glob("*.cpp"))
    command = ["g++", "-std=c++17", "-Wall", "-Wextra", "-Wpedantic", "-Werror",
               f"-I{SOLUTION / 'include'}",
               str(SOLUTION / "apps" / f"{app}.cpp"), *(str(s) for s in sources),
               "-o", str(binary)]
    compiled = subprocess.run(command, capture_output=True, text=True)
    if compiled.returncode != 0:
        raise SystemExit(f"{app} did not compile:\n{compiled.stderr}")
    ran = subprocess.run([str(binary)], capture_output=True, text=True,
                         encoding="utf-8", cwd=str(SOLUTION))
    if ran.returncode != 0:
        raise SystemExit(f"{app} failed:\n{ran.stderr}")
    return ran.stdout


def parse_social(text: str) -> dict:
    users: list[str] = []
    edges: list[dict] = []
    neighbours: dict[str, dict] = {}
    facts = []
    for line in text.splitlines():
        if m := re.fullmatch(r"(\d+) users, (\d+) follow links", line):
            facts.append(line)
        elif m := re.fullmatch(r"(.+) follows:(.*?)\s*\|\s*followed by:(.*)", line):
            user = m.group(1)
            follows = m.group(2).split()
            followed_by = m.group(3).split()
            if user not in users:
                users.append(user)
            for other in follows:
                if other not in users:
                    users.append(other)
            edges.extend({"from": user, "to": other} for other in follows)
            neighbours[user] = {"follows": follows, "followed_by": followed_by}
        elif re.fullmatch(r".+ follows .+ back: (true|false)", line):
            facts.append(line)
    return {
        "key": "social", "app": "social-network.cpp", "title": "Social network",
        "directed": True, "unit": "", "vertices": users, "edges": edges,
        "neighbours": neighbours, "facts": facts,
    }


def parse_tram(text: str) -> dict:
    stops: list[str] = []
    edges = []
    facts = []
    for line in text.splitlines():
        if m := re.fullmatch(r"\s*(.+?)\s*<->\s*(.+?):\s*([\d.]+)\s*min", line):
            a, b, weight = m.group(1), m.group(2), m.group(3)
            for stop in (a, b):
                if stop not in stops:
                    stops.append(stop)
            edges.append({"from": a, "to": b, "weight": weight})
        elif line and not re.fullmatch(r"\s*(.+?)\s*<->\s*(.+?):\s*[\d.]+\s*min", line):
            facts.append(line)
    return {
        "key": "tram", "app": "tram-network.cpp", "title": "Tram network",
        "directed": False, "unit": "min", "vertices": stops, "edges": edges,
        "facts": facts,
    }


def parse_map(text: str) -> dict:
    places: list[str] = []
    edges = []
    facts = []
    for line in text.splitlines():
        # the summary lines first: "straight Gare - Campus: 4.60977 km" has the
        # same shape as an edge, so the edge pattern must not see it
        if line.startswith(("route", "straight", "Manhattan")) or re.fullmatch(
                r"\d+ places, \d+ directed edges", line):
            facts.append(line)
        elif m := re.fullmatch(r"\s*(.+?)\s*-\s*(.+?):\s*([\d.]+)\s*km", line):
            a, b, weight = m.group(1), m.group(2), m.group(3)
            for place in (a, b):
                if place not in places:
                    places.append(place)
            edges.append({"from": a, "to": b, "weight": weight})
    return {
        "key": "map", "app": "geographic-map.cpp", "title": "Map",
        "directed": False, "unit": "km", "vertices": places, "edges": edges,
        "positions": read_positions(), "facts": facts,
    }


def read_positions() -> dict[str, list[float]]:
    """The map's own coordinates, read from the program's source, in kilometres."""
    source = (SOLUTION / "apps" / "geographic-map.cpp").read_text(encoding="utf-8")
    places = re.findall(r'"([^"]+)"',
                        re.search(r"places\s*=\s*\{([^}]*)\}", source).group(1))
    points = re.findall(r"\{([^{}]+)\}",
                        re.search(r"points\s*=\s*\{(.+)\};", source).group(1))
    return {name: [float(n) for n in point.split(",")]
            for name, point in zip(places, points)}


SECTION = {"Social network": "social", "Tram network": "tram", "Map": "map"}


def parse_queries(text: str) -> list[dict]:
    queries = []
    graph = None
    for line in text.splitlines():
        if m := re.match(r"(Social network|Tram network|Map)", line):
            graph = SECTION[m.group(1)]
        elif m := re.fullmatch(r"\s*(.+?) to (.+?): (.+)", line):
            rest = m.group(3)
            queries.append({
                "graph": graph, "from": m.group(1), "to": m.group(2),
                "path": [] if rest == "no path" else rest.split(" > "),
                "total": "",
            })
        elif m := re.fullmatch(r"\s*total: (.+)", line):
            queries[-1]["total"] = m.group(1)
    return queries


def count_tests() -> dict:
    suites = []
    for folder in sorted(p for p in UNIT.iterdir() if p.name.startswith("TP")):
        tests = folder / "solution" / "tests"
        gtest = pytest = 0
        for case in tests.glob("*.cpp"):
            gtest += len(re.findall(r"^\s*(?:TEST|TEST_F)\s*\(",
                                    case.read_text(encoding="utf-8"), re.M))
        for case in tests.glob("*.py"):
            pytest += len(re.findall(r"^\s*def test_",
                                     case.read_text(encoding="utf-8"), re.M))
        suites.append({"tp": folder.name[:3], "label": TP_LABELS[folder.name],
                       "gtest": gtest, "pytest": pytest})
    return {
        "suites": suites,
        "totals": {
            "gtest": sum(s["gtest"] for s in suites),
            "pytest": sum(s["pytest"] for s in suites),
            "all": sum(s["gtest"] + s["pytest"] for s in suites),
        },
    }


def write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                    encoding="utf-8")


def main() -> None:
    if shutil.which("g++") is None:
        raise SystemExit("g++ not found: the recorded run needs the compiler")
    with tempfile.TemporaryDirectory() as tmp:
        build_dir = Path(tmp)
        outputs = {app: run_app(app, build_dir) for app in APPS}

    graphs = {
        "runs": [parse_social(outputs["social-network"]),
                 parse_tram(outputs["tram-network"]),
                 parse_map(outputs["geographic-map"])],
        "queries": parse_queries(outputs["find-paths"]),
        "sources": ["TP4-oop-graphs/solution/apps/social-network.cpp",
                    "TP4-oop-graphs/solution/apps/tram-network.cpp",
                    "TP4-oop-graphs/solution/apps/geographic-map.cpp",
                    "TP4-oop-graphs/solution/apps/find-paths.cpp"],
    }
    write_json(WEB / "graphs.json", graphs)
    write_json(WEB / "tests.json", count_tests())
    print(f"wrote {WEB / 'graphs.json'} and {WEB / 'tests.json'}")


if __name__ == "__main__":
    main()
