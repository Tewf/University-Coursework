#!/usr/bin/env python3
"""Builds the figure data for this module's page.

Counts the lines of every exercise file the block holds and writes them to
web/paradigms.json, which index.html draws side by side, module against module
and then file against file. Run it from the repository root:

    python3 Bachelor/SecondSemestreLanguage/web/build.py

Standard library only, so any Python 3 runs it.
"""
from __future__ import annotations

import json
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent

# The three modules, in the order the page's cards list them.
MODULES = [
    {"id": "racket", "name": "Racket", "href": "DrRacket/", "folder": "DrRacket", "ext": ".rkt"},
    {"id": "prolog", "name": "Prolog", "href": "Prolog/", "folder": "Prolog", "ext": ".pl"},
    {"id": "sql", "name": "SQL", "href": "SQL/", "folder": "SQL", "ext": ".sql"},
]

# The one file that is a project rather than an exercise sheet; the page draws
# it in the second colour.
PROJECTS = {"Prolog/StrategyTournament/Code.pl"}


def lines_of(path: Path) -> int:
    return len(path.read_text(encoding="utf-8", errors="replace").splitlines())


def main() -> None:
    modules = []
    exercises = []
    for mod in MODULES:
        files = sorted(
            (UNIT / mod["folder"]).rglob(f"*{mod['ext']}"),
            key=lambda p: p.relative_to(UNIT).as_posix().lower(),
        )
        total = 0
        for path in files:
            rel = path.relative_to(UNIT).as_posix()
            count = lines_of(path)
            total += count
            exercises.append({
                "module": mod["id"],
                "label": path.stem.removeprefix("g1-"),
                "file": rel,
                "lines": count,
                "project": rel in PROJECTS,
            })
        modules.append({
            "id": mod["id"],
            "name": mod["name"],
            "href": mod["href"],
            "files": len(files),
            "lines": total,
        })

    data = {"modules": modules, "exercises": exercises}
    out = Path(__file__).resolve().parent / "paradigms.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("wrote " + out.relative_to(UNIT.parent).as_posix() + ": "
          + ", ".join(f"{m['name']} {m['lines']} lines in {m['files']} files" for m in modules))


if __name__ == "__main__":
    main()
