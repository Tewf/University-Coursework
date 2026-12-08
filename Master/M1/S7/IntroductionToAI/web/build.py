"""Build the parent page's figure data: web/labs.json.

Run from the repository root (the page's acceptance does the same):

    python3 Master/M1/S7/IntroductionToAI/web/build.py

The IntroductionToAI page is a parent page: its folder holds the two child
units MachineLearning/ and SymbolicAI/, each with its own page. The one
comparable measure across the children is the solution code each lab holds,
counted from this folder's own tracked files:

- a machine-learning lab is a solved notebook; its code is the source lines of
  the notebook's non-empty code cells (the subject's pre-filled cells with it,
  since the solved notebook is the artifact a visitor opens);
- a symbolic-AI lab is a set of Python scripts; each published script counts
  as one block and all its lines;
- Lab6 also carries model.py and utils.py beside its notebook: they differ
  from the handout's, so they are derived work and published with it.

What is never counted: data files (.csv, .tsv, .lst, figures), the shared
seed.py (one file, symlinked into every machine-learning solution folder),
and the code the staff provided as-is, which .publishignore withholds from
the public copy (utilsDL.py in Lab5, utils.py in Lab7, familyTree.py and
test-pyDatalog.py in SymbolicAI/Lab1). A visitor can check every number
against the public repository, which is the point.

Standard library only, so the page's check can rerun it anywhere.
"""

import json
from pathlib import Path

UNIT = Path(__file__).resolve().parent.parent          # Master/M1/S7/IntroductionToAI
OUT = Path(__file__).resolve().parent / "labs.json"    # web/labs.json

# Staff-provided code, withheld from the public copy by .publishignore, so
# never counted as solution work. (lab folder name, file name)
STAFF_PROVIDED = {
    ("Lab5-deep-learning", "utilsDL.py"),
    ("Lab7-recurrent-networks", "utils.py"),
    ("Lab1-datalog", "familyTree.py"),
    ("Lab1-datalog", "test-pyDatalog.py"),
}

# Half -> (folder, short bar tag per lab). Titles are the ones the page's own
# practicals cards carry, kept here so the figure and the cards agree.
HALVES = [
    ("MachineLearning/", "Machine learning", [
        ("Lab1-performance-evaluation", "ML 1",
         "Evaluating a classifier on the breast-cancer data"),
        ("Lab2-supervised-ml", "ML 2",
         "SVMs, trees and forests on avalanche data"),
        ("Lab3-unsupervised-learning", "ML 3",
         "Clustering and reducing handwritten digits"),
        ("Lab4-regularization", "ML 4",
         "A sparse logistic regression for IBD"),
        ("Lab5-deep-learning", "ML 5",
         "From linear regression to CNNs in PyTorch"),
        ("Lab6-fine-tuning", "ML 6",
         "Fine-tuning a pretrained ResNet18"),
        ("Lab7-recurrent-networks", "ML 7",
         "Recurrent networks for time-series prediction"),
    ]),
    ("SymbolicAI/", "Symbolic AI", [
        ("Lab1-datalog", "SY 1",
         "Datalog rule bases, family trees and journeys"),
        ("Lab2-constraint-programming", "SY 2",
         "N-queens, Sudoku, cryptarithmetic and family models"),
    ]),
]


def count_notebook(path: Path) -> tuple[int, int]:
    """(lines, blocks) of a solved notebook: its non-empty code cells."""
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    code = [c for c in cells
            if c["cell_type"] == "code" and "".join(c["source"]).strip()]
    return sum(len(c["source"]) for c in code), len(code)


def count_script(path: Path) -> tuple[int, int]:
    """(lines, blocks) of one Python script: all its lines, one block."""
    return len(path.read_text(encoding="utf-8").splitlines()), 1


def lab_row(half_folder: str, slug: str, tag: str, title: str) -> dict:
    solution = UNIT / half_folder / slug / "solution"
    files, lines, blocks = [], 0, 0
    for nb in sorted(solution.glob("*.ipynb")):
        l, b = count_notebook(nb)
        files.append(f"{half_folder}{slug}/solution/{nb.name}")
        lines, blocks = lines + l, blocks + b
    for py in sorted(solution.glob("*.py")):
        if py.is_symlink():            # seed.py: one shared file in every lab
            continue
        if (slug, py.name) in STAFF_PROVIDED:
            continue
        l, b = count_script(py)
        files.append(f"{half_folder}{slug}/solution/{py.name}")
        lines, blocks = lines + l, blocks + b
    if not files:
        raise SystemExit(f"no solution files found under {solution}")
    return {"tag": tag, "title": title, "lines": lines, "blocks": blocks,
            "files": files}


def main() -> None:
    data = {"halves": [
        {"key": "ml" if page.endswith("MachineLearning/") else "sym",
         "name": name, "page": page,
         "labs": [lab_row(page, slug, tag, title)
                  for slug, tag, title in labs]}
        for page, name, labs in HALVES
    ]}
    OUT.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n",
                   encoding="utf-8")
    total = sum(l["lines"] for h in data["halves"] for l in h["labs"])
    print(f"{OUT.relative_to(UNIT.parents[3])}: "
          f"{total} lines of solution code across "
          f"{sum(len(h['labs']) for h in data['halves'])} labs")


if __name__ == "__main__":
    main()
