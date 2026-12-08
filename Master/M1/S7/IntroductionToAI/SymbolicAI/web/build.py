#!/usr/bin/env python3
"""Copy the SymbolicAI labs' recorded results into the data files the page fetches.

Reads the rendered explained books committed under Lab1-datalog/ and
Lab2-constraint-programming/ (tracked here, withheld from the public copy by
.publishignore) and writes web/queens.json, web/queens-frames.json and
web/ancestors.json. Run from the repository root:

    python3 Master/M1/S7/IntroductionToAI/SymbolicAI/web/build.py

Contract: every number written is copied verbatim from the files below, nothing
computed, rounded or estimated; the output is deterministic, so a rebuild gives
the same bytes. Standard library only.
"""
from __future__ import annotations

import json
import re
from html import unescape
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent
WEB = UNIT / "web"

# The rendered pages the numbers are read from.
LAB2_SECTIONS = UNIT / "Lab2-constraint-programming/solution-explained/_book/sections"
TIMING_PAGE = LAB2_SECTIONS / "03-timing-the-two-models/section.html"
MODELS_PAGE = LAB2_SECTIONS / "02-n-queens-two-ways/section.html"
ANCESTORS_PAGE = LAB2_SECTIONS / "07-ancestors-and-overlaps/section.html"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="ignore")


def strip_tags(fragment: str) -> str:
    """The text of an HTML fragment, tags removed and entities resolved."""
    return unescape(re.sub(r"<[^>]+>", "", fragment))


def pre_blocks(page: str) -> list[str]:
    """The text of every <pre> block of a page, in document order."""
    return [strip_tags(m) for m in re.findall(r"<pre[^>]*>(.*?)</pre>", page, re.S)]


def table_rows(page: str, header_word: str) -> list[list[str]]:
    """The data rows of the first <table> whose header holds `header_word`."""
    for table in re.findall(r"<table[^>]*>(.*?)</table>", page, re.S):
        if header_word not in strip_tags(table):
            continue
        rows = []
        for tr in re.findall(r"<tr[^>]*>(.*?)</tr>", table, re.S):
            cells = [strip_tags(c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", tr, re.S)]
            if cells and cells[0].isdigit():
                rows.append(cells)
        return rows
    return []


def build_queens() -> dict:
    """Solve times per model and size, and the solver's counters, from chapter 3."""
    page = read(TIMING_PAGE)
    timing = re.compile(
        r"^\s*(\d+)\s*\|\s*(binary|global)\s*\|\s*(\d+)\s*\|\s*([\d.]+)\s*\|\s*([\d.]+)\s*\|\s*(\w+)\s*$",
        re.M,
    )
    solve: dict[str, dict[str, dict]] = {}
    for block in pre_blocks(page):
        for m in timing.finditer(block):
            n, model, constraints, build_s, solve_s, status = m.groups()
            solve.setdefault(model, {})[n] = {
                "constraints": int(constraints),
                "build_s": float(build_s),
                "solve_s": float(solve_s),
                "status": status,
            }
    settings = re.search(r"WORKERS = (\d+), TIME_LIMIT_SECONDS = ([\d.]+)", " ".join(pre_blocks(page)))

    counters: dict[str, dict[str, dict]] = {}
    counter_sizes: list[int] = []
    for n, model, booleans, branches, conflicts, propagations, wall_s in table_rows(page, "Booleans"):
        counters.setdefault(model, {})[n] = {
            "booleans": int(booleans),
            "branches": int(branches),
            "conflicts": int(conflicts),
            "propagations": int(propagations),
            "wall_s": float(wall_s),
        }
        if int(n) not in counter_sizes:
            counter_sizes.append(int(n))

    return {
        "source": str(TIMING_PAGE.relative_to(UNIT)),
        "settings": {"workers": int(settings.group(1)), "cap_s": float(settings.group(2)),
                     "sizes": sorted({int(n) for model in solve.values() for n in model})},
        "solve": solve,
        "counters": {"sizes": counter_sizes, **counters},
    }


def build_frames() -> dict:
    """The 4-queens propagation frames the book replays, from chapter 2's ojs data."""
    page = read(MODELS_PAGE)
    m = re.search(r'<script type="ojs-define">(.*?)</script>', page, re.S)
    defined = {d["name"]: d["value"] for d in json.loads(m.group(1))["contents"]}
    frames = defined["queens_frames"]
    size = defined["queens_size"]
    return {
        "source": str(MODELS_PAGE.relative_to(UNIT)),
        "size": size,
        "solution": [frames[-1]["domains"][c][0] for c in range(size)],  # the last frame's single rows
        "frames": frames,
    }


def build_ancestors() -> dict:
    """Arya Stark's ancestors per generation, as chapter 7's script printed them."""
    generation = re.compile(r"^\s*([a-z-]+)\s*\((\d+)\):\s*(.+?)\s*$")
    runtime = re.compile(r"^\(([\d.]+) s for the six models\)\s*$")
    out = {"source": str(ANCESTORS_PAGE.relative_to(UNIT)), "who": "Arya Stark",
           "runtime_s": None, "generations": []}
    for block in pre_blocks(read(ANCESTORS_PAGE)):
        for line in block.splitlines():
            if (r := runtime.match(line)):
                out["runtime_s"] = float(r.group(1))
            elif (g := generation.match(line)):
                out["generations"].append({
                    "label": g.group(1),
                    "count": int(g.group(2)),
                    "names": [name.strip() for name in g.group(3).split(",")],
                })
    return out


def write(name: str, data: dict) -> None:
    path = WEB / name
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"wrote {path.relative_to(UNIT)}")


def main() -> None:
    write("queens.json", build_queens())
    write("queens-frames.json", build_frames())
    write("ancestors.json", build_ancestors())


if __name__ == "__main__":
    main()
