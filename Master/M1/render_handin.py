#!/usr/bin/env python3
"""Render a hand-in `.qmd` to its executed `.ipynb`, without the machine's kernel path.

    python3 Master/M1/render_handin.py <Lab>/solution/<Lab>.qmd

Runs `quarto render <file> --to ipynb` in the file's folder, then drops the
`path` Quarto writes into the notebook's kernelspec: it names this machine's
conda env, which the push hook refuses and which no other machine shares. The
kernel keeps its name, which is all a notebook needs to find it.
"""
import json
import subprocess
import sys
from pathlib import Path


def render(qmd):
    qmd = Path(qmd).resolve()
    subprocess.run(["quarto", "render", qmd.name, "--to", "ipynb"], cwd=qmd.parent, check=True)
    notebook_path = qmd.with_suffix(".ipynb")
    notebook = json.loads(notebook_path.read_text(encoding="utf-8"))
    notebook.get("metadata", {}).get("kernelspec", {}).pop("path", None)
    notebook_path.write_text(json.dumps(notebook, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    return notebook_path


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    print("wrote", render(sys.argv[1]))
