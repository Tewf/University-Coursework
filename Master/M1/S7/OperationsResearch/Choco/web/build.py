"""Build the unit page's figure data from the books' saved solver runs.

Run from the repository root (the acceptance reruns it there):

    python3 Master/M1/S7/OperationsResearch/Choco/web/build.py

Reads only this unit's own tracked files: the rendered Quarto books under
``*/solution-explained/_book/``, whose cells keep the output of every run the
pages' figures cite. Writes, byte for byte deterministically:

    web/magic-series.json   the fail counters of the magic-series enumeration,
                            with and without the two redundant sums
    web/channelings.json    the two car-sequencing channelings compared by the
                            provided driver on every instance

Parsing rule kept throughout: a plain ``<pre>`` block in a rendered section is
a cell's stored output; the ``sourceCode`` blocks are code, never parsed.
Standard library only, so the page rebuilds anywhere Python 3 runs.
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
WEB = UNIT / "web"

# a stored cell output: <pre> with no class (code cells carry sourceCode classes)
PRE_OPEN = "<" + "pre" + ">"
PRE_CLOSE = "</" + "pre" + ">"

# "n =  10, with sums : 1 series,      8 nodes,      7 fails, 0.00 s"
COUNTED = re.compile(
    r"n =\s*(\d+), (with sums|counts only)\s*:\s*(\d+) series,\s*"
    r"(\d+) nodes,\s*(\d+) fails,\s*([\d.]+) s"
)
# "counts only, n = 100: 101768 fails, 10.7 s" (the trap cell, no node count)
TRAP = re.compile(r"counts only, n = (\d+): (\d+) fails, ([\d.]+) s")
# "ford10_3_4.car | M1-IfThen | SAT | fails=11 | time=0.0004s"
DRIVER = re.compile(
    r"([\w.]+\.car) \| (M1-IfThen|M2-Element) \| (SAT|UNSAT) \| "
    r"fails=(\d+) \| time=([\d.]+)s"
)
# "    state=TERMINATED my_check=True sol=[1, 2, ...]" following a driver line
STATE = re.compile(r"state=(TERMINATED|STOPPED)")


def outputs(section: Path) -> str:
    """Every stored cell output of a rendered section, tags stripped."""
    blocks = re.findall(PRE_OPEN + "(.*?)" + PRE_CLOSE, section.read_text(encoding="utf-8"), re.S)
    return "\n".join(html.unescape(re.sub(r"<[^>]+>", "", b)) for b in blocks)


def find_section(practical: str) -> Path:
    """The one rendered section of a practical (each book here has exactly one)."""
    sections = sorted((UNIT / practical / "solution-explained" / "_book" / "sections").glob("*/section.html"))
    if len(sections) != 1:
        raise SystemExit(f"{practical}: expected one rendered section, found {len(sections)}")
    return sections[0]


def build_magic_series() -> dict:
    """The counters of the magic-series enumeration, both models, by length."""
    source = find_section("07-magic-series")
    text = outputs(source)
    runs: dict[int, dict] = {}
    for n, model, series, nodes, fails, seconds in COUNTED.findall(text):
        runs.setdefault(int(n), {})[model.replace(" ", "_")] = {
            "series": int(series), "nodes": int(nodes),
            "fails": int(fails), "seconds": seconds,
        }
    for n, fails, seconds in TRAP.findall(text):
        # the run without sums at length 100, printed by the trap cell with
        # fails and time only, so the counts it does not hold stay null
        runs.setdefault(int(n), {})["counts_only"] = {
            "series": None, "nodes": None, "fails": int(fails), "seconds": seconds,
        }
    return {
        "source": str(source.relative_to(UNIT)),
        "runs": [ {"n": n, **runs[n]} for n in sorted(runs) ],
    }


def build_channelings() -> dict:
    """The driver's comparison of the two channelings, with each search state."""
    source = find_section("10-car-sequencing")
    lines = outputs(source).splitlines()
    instances: dict[str, dict] = {}
    # walk driver line + state line pairs; the pairing is what tells a proven
    # UNSAT (TERMINATED) from a search stopped by the driver's time limit
    for i, line in enumerate(lines):
        found = DRIVER.search(line)
        if not found:
            continue
        file, model, sat, fails, time = found.groups()
        state = STATE.search(lines[i + 1]) if i + 1 < len(lines) else None
        entry = instances.setdefault(file.replace(".car", ""), {"file": file})
        entry[model] = {"fails": int(fails), "time": time}
        if state:
            # the search state decides the status the page may claim: only a
            # TERMINATED search proves anything, so a stopped one reads "open"
            entry["status"] = sat if state.group(1) == "TERMINATED" else "open"
    return {
        "source": str(source.relative_to(UNIT)),
        "instances": list(instances.values()),
    }


def write_json(name: str, payload: dict) -> None:
    """Write one data file, stable across runs (fixed key order and layout)."""
    (WEB / name).write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")


def main() -> int:
    write_json("magic-series.json", build_magic_series())
    write_json("channelings.json", build_channelings())
    return 0


if __name__ == "__main__":
    sys.exit(main())
