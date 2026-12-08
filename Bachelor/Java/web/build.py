#!/usr/bin/env python3
"""Recount Bachelor/Java/web/units.json from the folder's tracked Java sources.

Run from the repository root (the acceptance does):

    python3 Bachelor/Java/web/build.py

Standard library only. The JSON is a pure function of the tracked files, so
running this twice writes the same bytes. What is counted, per part:

  files  every tracked .java file of the part
  lines  its non-blank lines, comments included

Parts are the folder's own divisions: one TD or TM folder of the OOP syllabus,
one package of the Battleship engine, its module declaration and its replay
recorder. Paths in the JSON are relative to Bachelor/Java/, the page's folder,
so a tooltip can name the folder a bar counts.
"""
import json
import subprocess
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]          # .../Bachelor/Java
ROOT = UNIT.parents[1]                              # the repository root

# The engine's packages, under short English labels that fit a bar chart's
# label gutter; the JSON keeps the folder, so nothing is renamed on disk.
ENGINE_LABELS = {
    "bataillenavale": "game",
    "heuristic": "aiming",
    "interfacegraphique": "gui",
    "joueurs": "players",
    "logique": "logic",
    "statistique": "stats",
}


def tracked_java() -> list[str]:
    """The unit's tracked .java files, as paths relative to the unit."""
    out = subprocess.run(
        ["git", "ls-files", "-z", "--", str(UNIT.relative_to(ROOT))],
        cwd=ROOT, capture_output=True, check=True,
    ).stdout.decode()
    files = [p for p in out.split("\0") if p.endswith(".java")]
    # paths come back relative to the root already; keep them that way and
    # rebase the prefix so the JSON can stay page-relative
    prefix = str(UNIT.relative_to(ROOT)) + "/"
    return [p[len(prefix):] for p in files if p.startswith(prefix)]


def part_of(rel: str) -> tuple[str, str] | None:
    """(label, folder) of the part a tracked .java file belongs to."""
    if rel.startswith("OOP/TD/src/") or rel.startswith("OOP/TM/src/"):
        folder = rel.split("/")[3]                  # TD3, TM1, TM3bis...
        return folder, "/".join(rel.split("/")[:4])
    if rel.startswith("BattleshipAI/src/"):
        rest = rel[len("BattleshipAI/src/"):]
        if "/" in rest:                             # a package folder
            pkg = rest.split("/")[0]
            return ENGINE_LABELS.get(pkg, pkg), f"BattleshipAI/src/{pkg}"
        return "module", "BattleshipAI/src"         # module-info.java
    if rel.startswith("BattleshipAI/tools/"):
        return "replays", "BattleshipAI/tools"
    return None


def main() -> None:
    parts: dict[str, dict[str, dict]] = {
        "Object-oriented programming": {},
        "Battleship AI": {},
    }
    hrefs = {
        "Object-oriented programming": "OOP/",
        "Battleship AI": "BattleshipAI/",
    }
    for rel in tracked_java():
        where = part_of(rel)
        if where is None:
            continue
        unit = ("Battleship AI" if rel.startswith("BattleshipAI/")
                else "Object-oriented programming")
        label, folder = where
        entry = parts[unit].setdefault(
            label, {"label": label, "path": folder, "files": 0, "lines": 0})
        entry["files"] += 1
        entry["lines"] += sum(
            1 for ln in (UNIT / rel).read_text(encoding="utf-8",
                                               errors="ignore").splitlines()
            if ln.strip())

    units = []
    for name, table in parts.items():
        entries = sorted(table.values(), key=lambda e: e["path"])
        units.append({
            "name": name,
            "href": hrefs[name],
            "totals": {
                "files": sum(e["files"] for e in entries),
                "lines": sum(e["lines"] for e in entries),
            },
            "parts": entries,
        })

    target = Path(__file__).resolve().parent / "units.json"
    target.write_text(
        json.dumps({"units": units}, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8")
    print(f"{target.relative_to(ROOT)}: "
          + ", ".join(f"{u['name']} {u['totals']['files']} files "
                      f"{u['totals']['lines']} lines" for u in units))


if __name__ == "__main__":
    main()
