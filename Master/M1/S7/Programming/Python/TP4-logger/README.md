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

The logged version of the TP3 command is a new driver here, importing TP3's
`image_dataset` package from `../TP3-cli-tool/solution` unchanged, so TP3 stays
its own answer.

## Layout

Two folders:

- `solution/` holds what the handout asks for: the package `own_logger/`
  (`levels`, `writing`, `calls`, `logger`, `static_logger`, `singleton`), the
  driver `organise_images_logged.py` (TP3's command with standard or own logging)
  and the tests in `tests/`. `pytest.ini` puts TP3's solution folder on the path,
  because the driver imports `image_dataset` from there.
- `solution-explained/` holds the step-by-step notebook
  `TP4-logger-explained.ipynb`: each question's explanation, the code it explains
  (shown from `../solution/`, never copied) and its output. Its runs write into
  `solution-explained/build/`, which git ignores.

## Running it

Open the notebook with the kernel "Python (m1ai-programming)" and run it top to
bottom from `solution-explained/`; or from a shell:

```bash
conda activate m1ai-programming
cd solution-explained
jupyter nbconvert --to notebook --execute --inplace TP4-logger-explained.ipynb
cd ../solution
PYTHONPATH=../../TP3-cli-tool/solution python organise_images_logged.py SOURCE_DIR TARGET_DIR --log-level DEBUG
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
