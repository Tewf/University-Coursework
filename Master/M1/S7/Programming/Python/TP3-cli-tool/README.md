# Python TP3: A command-line duplicate finder

A click command-line tool: walking a directory, hashing files, handling duplicates and corrupt images, resizing, and reporting.

## State

All ten questions are done and run. The course's image dataset was not shipped
with the subject, so its expected 639 files and 191 duplicates are not
reproduced. Every run uses a small tree that `sample_tree.py` generates instead:
18 `.jpg` files, 4 of them copies, 2 broken. On it the command reports
18 found and 4 duplicates, skips the 2 broken files with an error, and writes 12
padded images and `mapping.json`. The 16 pytest tests pass (the notebook runs them).

Two choices differ from the subject's wording. Images are copied, not moved, so
the source survives a run. Numbering starts at `image_00001.jpg`, as the
question says, although the JSON example starts at zero.

## Layout

Two folders:

- `solution/` holds what the handout asks for: the click command `main.py`, the
  package `image_dataset/`, `sample_tree.py` and the pytest tests. Nothing was
  provided besides the handout.
- `solution-explained/` holds the step-by-step notebook,
  `TP3-cli-tool-explained.ipynb`: the explanation of each question, the code of
  `solution/` shown where it answers it, and what the real files print when run.

| Path in `solution/` | Role |
|------|------|
| `image_dataset/finding.py` | find `.jpg` files, group them by content hash (Q2–Q4) |
| `image_dataset/checking.py` | tell whether an image decodes (Q5) |
| `image_dataset/target.py` | prepare the target directory, name the files (Q6–Q7) |
| `image_dataset/resizing.py` | copy, then pad to size (Q7–Q8) |
| `image_dataset/mapping.py` | write the renaming as JSON (Q10) |
| `main.py` | the click command, with the tqdm bar (Q1, Q4, Q7, Q9) |
| `sample_tree.py` | build the test tree of images |
| `tests/`, `pytest.ini` | pytest, on trees built in a temporary folder |

The library prints nothing; only `main.py` talks to the user, so TP4 reuses the
package as it is. Runs write into `solution/build/`, which git ignores.

## Running it

From `solution/`, with the environment active:

```bash
conda activate m1ai-programming
python sample_tree.py build/sample-images
python main.py build/sample-images build/dataset
python -m pytest -q
```

The notebook runs the same commands: open it with the kernel
"Python (m1ai-programming)", or execute it with `jupyter nbconvert --to notebook
--execute --inplace TP3-cli-tool-explained.ipynb` from `solution-explained/`.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - Python/TP3 - Command-Line Duplicate Finder.md`.

## Source material

The handout is by E. Foussard and J. Perier-Camby (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. The code the handout provides is listed above and is
credited in NOTICE.
