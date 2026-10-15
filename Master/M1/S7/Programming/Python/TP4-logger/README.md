# Python TP4: Logging, then a logger of your own

The standard logging module, then a logger class of your own: levels, file output, decorators, a static class and a singleton.

## State

All eleven questions are done and run, the optional question 9 included, and the
13 pytest tests pass. The TP3 runs use that TP's generated sample tree, since the
course's dataset was not shipped: 18 found, 4 duplicates, 2 corrupted,
12 written, with either logger.

One finding is worth keeping. Passing the level to `logging.basicConfig` sets it
on the root logger, and a DEBUG run then held 50 lines of Pillow's own debug
output out of 68. Setting the level on the program's logger left the 18 lines
that are its own.

The logged version of the TP3 command is a new driver here. TP3's
`image_dataset` package and its `sample_tree.py` are copied unchanged into
`solution/`, so the hand-in runs on its own and TP3 stays its own answer.

## Layout

Two folders:

- `solution/` holds what the handout asks for: the package `own_logger/`
  (`levels`, `writing`, `calls`, `logger`, `static_logger`, `singleton`), the
  driver `organise_images_logged.py` (TP3's command with standard or own logging),
  TP3's package `image_dataset/` and generator `sample_tree.py`, copied
  unchanged, and the tests in `tests/`. Everything runs from `solution/` with
  nothing outside it.
- `solution-explained/` holds the explained Quarto book,
  a lesson per question: what is asked, the plan, each step with its keywords, the code from `solution/` shown (never copied) and run. Its runs write into
  `solution-explained/build/`, which git ignores.

## Running it

Render the book with `quarto render` from `solution-explained/` (its code runs on
the kernel "Python (m1ai-programming)", and its output `_book/` is committed and served by the site); or
from a shell:

```bash
conda activate m1ai-programming
cd solution-explained
quarto render
cd ../solution
python sample_tree.py build/sample-images
python organise_images_logged.py build/sample-images build/dataset --log-level DEBUG
python -m pytest -q
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - Python/TP4 - Logging.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. The code the handout provides is listed above and is
credited in NOTICE.
