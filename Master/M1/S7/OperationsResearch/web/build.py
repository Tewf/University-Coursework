"""Build web/halves.json: the two halves of the course, measured from their own files.

For every exercise folder under OPL/ and Choco/, counts the lines of the model
handed in (solution/, the grader's symlinks into handout/ excluded) and of the
independent check beside its explained book (solution-explained/, the book's
display helper excluded), plus the instance data files it solves. Titles come
from the tables in this folder's README.md, so nothing is typed by hand.

Standard library only, and cwd-independent: run from the repository root as

    python3 Master/M1/S7/OperationsResearch/web/build.py

which rewrites web/halves.json beside this script, sorted and stable, so a
rerun on an unchanged tree reproduces the file byte for byte.
"""
import json
import re
from pathlib import Path

UNIT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "halves.json"

# The book scaffolding every solution-explained/ imports, not a check.
NOT_A_CHECK = {"explained_setup.py"}

HALVES = [
    {"key": "OPL", "label": "OPL", "blurb": "linear and integer programs in OPL, solved with CPLEX",
     "model_kind": "OPL model", "check_kind": "PuLP twin"},
    {"key": "Choco", "label": "Choco", "blurb": "constraint programs in pychoco",
     "model_kind": "pychoco model", "check_kind": "recomputing script"},
]

# A README.md table row: | [OPL/01-opl-example/](OPL/01-opl-example/) | Title | ... |
ROW = re.compile(r"^\| \[(OPL|Choco)/(\d{2}-[a-z0-9-]+)/\]\([^)]*\) \| (.+?) \|", re.M)


def titles():
    """Exercise titles keyed by 'OPL/01-opl-example', from the course README's tables."""
    found = {}
    for half, slug, title in ROW.findall((UNIT / "README.md").read_text(encoding="utf-8")):
        found[f"{half}/{slug}"] = title
    return found


def lines_of(path):
    return len(path.read_text(encoding="utf-8", errors="replace").splitlines())


def measure_exercise(folder):
    """One exercise: its handed-in model files, its check scripts, its instance files."""
    solution, explained = folder / "solution", folder / "solution-explained"
    model, check, instances = [], [], 0
    if solution.is_dir():
        for f in sorted(solution.rglob("*")):
            if f.is_dir():
                continue
            if f.suffix in (".mod", ".py"):
                # The handed-in model or script sits at the top of solution/;
                # the grader's runner and instance readers are symlinks into
                # handout/, withheld from the public copy, so not the work.
                if f.parent == solution and not f.is_symlink():
                    model.append({"name": f.name, "lines": lines_of(f)})
            elif f.suffix in (".dat", ".car", ".mill"):
                # Instance data, the exercise's own or linked beside it in
                # Caseine's lib/ layout; the link counts even where its
                # target stays withheld.
                if f.is_file() or f.is_symlink():
                    instances += 1
    if explained.is_dir():
        for f in sorted(explained.glob("*.py")):
            if f.name not in NOT_A_CHECK:
                check.append({"name": f.name, "lines": lines_of(f)})
    return model, check, instances


def main():
    names = titles()
    halves = []
    for meta in HALVES:
        exercises = []
        for folder in sorted((UNIT / meta["key"]).iterdir()):
            if not folder.is_dir() or not folder.name[:1].isdigit():
                continue
            model, check, instances = measure_exercise(folder)
            exercises.append({
                "n": folder.name[:2],
                "slug": folder.name,
                "title": names[f"{meta['key']}/{folder.name}"],
                "model": model,
                "check": check,
                "instances": instances,
            })
        halves.append({**meta, "exercises": exercises})
    OUT.write_text(json.dumps({"halves": halves}, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{OUT.relative_to(UNIT.parent.parent)}: "
          + ", ".join(f"{h['label']} {len(h['exercises'])} exercises" for h in halves))


if __name__ == "__main__":
    main()
