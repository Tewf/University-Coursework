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
`image_dataset` package unchanged, so TP3 stays its own answer.

## Layout

Everything is in `solution/`.

| Path | Role |
|------|------|
| `own_logger/levels.py` | the `LogLevel` enumeration, 10 to 50 (Q5) |
| `own_logger/writing.py` | format a line, send it to files or the console (Q3, Q6) |
| `own_logger/calls.py` | the wrapper that logs a call (Q8–Q9) |
| `own_logger/logger.py` | the `Logger` class (Q3–Q6, Q8–Q9) |
| `own_logger/static_logger.py` | `StaticLogger`, which cannot be instantiated (Q10) |
| `own_logger/singleton.py` | a class-decorator singleton and a `__new__` singleton (Q11) |
| `organise_images_logged.py` | TP3's command with standard or own logging (Q1–Q2, Q7–Q8) |
| `tests/` | pytest |

`pytest.ini` puts TP3's `solution/` on the import path; the command needs the
same through `PYTHONPATH`. Runs write into `solution/build/`, which git ignores.

## Running it

```bash
conda activate m1ai-programming
cd solution
python -m pytest -q
export PYTHONPATH=../../TP3-cli-tool/solution
python ../../TP3-cli-tool/solution/sample_tree.py build/sample-images
python organise_images_logged.py build/sample-images build/dataset --log-level DEBUG
python organise_images_logged.py build/sample-images build/dataset2 --own-logger --log-file build/run.log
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
