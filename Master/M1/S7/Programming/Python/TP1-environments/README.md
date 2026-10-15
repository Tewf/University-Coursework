# Python TP1: Environments and packages

Virtual environments with venv and pip, then uv, then notebooks running against each. Built around a weather API.

## State

All eight questions are done and verified. The work is in `solution/`; the
step-by-step explanation is one Quarto book,
[`solution-explained/`](solution-explained/),
one section per question. Both exercises passed the checkers the
handout recommends (`pylint` 10.00/10, `mypy` clean; recorded in the book)
and carry 17 tests between them that run offline (in the projects and in the book), so the
contracts hold without asking the API what today's weather is. The `uv` and
network steps are shown as recorded output, since `uv` is not part of the
course environment.

## What the handout provides

`provided-files.zip`, which holds one file, `meteo.py`. It was unpacked into
the first exercise's project, as `solution/venv-and-pip/meteo.py`, and
`plot_temperature` is implemented into it, which makes it derived work; the
archive stays beside this README for reference, the `provided-files/` wrapper
it unpacked into does not.

## Layout

Two folders hold the practical. `solution/` holds what the handout asks for: the
two projects, with their code, tests and environment files. `solution-explained/`
holds the Quarto book, a lesson per question that states what is asked, lays out the plan, explains each step with its keywords, and imports the code of `solution/` to show and run it without keeping a second copy.

Inside `solution/`, one folder per exercise, because the practical is a comparison: the same weather
API reached through two environment tools, kept side by side so the difference is
visible rather than described. Each folder has its own README and an
`environment_check.ipynb` that checks the packages import inside that environment.

| Folder | Exercise | Environment | Kept as files |
|--------|----------|-------------|---------------|
| [`venv-and-pip/`](solution/venv-and-pip) | Past temperatures, plotted (Q1–Q3, Q8) | `venv` + `pip`, frozen to `requirements.txt` | `requirements.txt` |
| [`WeatherMapApp/`](solution/WeatherMapApp) | Live weather on a map of France (Q4–Q7) | `uv`, declared in `pyproject.toml` + `uv.lock` | `pyproject.toml`, `uv.lock`, `.python-version` |

Neither `.venv/` is committed: both rebuild from the files above, which is the
claim the practical asks you to verify, and it was verified by deleting one.

## Running it

Render the book with `quarto render` from `solution-explained/`; its cells run on the
kernel "Python (m1ai-programming)", it needs no network, and its output `_book/` is committed and served by the site. To work on the projects themselves,
exercise 1 uses `venv` and `pip` as the handout sets out, not the course's conda
environment, since the tooling is the subject here. Exercise 2 uses `uv`, which
needs no activation step.

```bash
cd solution/venv-and-pip && python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt && python -m pytest -q && python meteo.py

cd ../WeatherMapApp && uv run pytest -q && uv run python main.py
```

The map needs an image
that is downloaded rather than committed. The first run fetches it from
Wikimedia Commons and caches it; every run after that is offline.

## References used

Beyond the handout. Each is cited with its trail in the book section that used it.

| Reference | What it settled | Step |
|---|---|---|
| [PEP 668](https://peps.python.org/pep-0668/) | Why the system interpreter refuses `pip install` | 1 |
| matplotlib [`fill_between_demo.py`](https://github.com/matplotlib/matplotlib/blob/v3.11.1/galleries/examples/lines_bars_and_markers/fill_between_demo.py) | The filled band, and lightening it with `alpha` | 2 |
| matplotlib [`ticks/date.py`](https://github.com/matplotlib/matplotlib/blob/v3.11.1/galleries/examples/ticks/date.py) | Why a date axis needs no configuring | 2 |
| matplotlib [`quick_start.py`](https://github.com/matplotlib/matplotlib/blob/v3.11.1/galleries/users_explain/quick_start.py) | The optional-`ax` helper signature | 2 |
| matplotlib [#27140](https://github.com/matplotlib/matplotlib/issues/27140) | The stub gap the `type: ignore` comments name | 2 |
| [`pip freeze`](https://pip.pypa.io/en/stable/cli/pip_freeze/) | What a freeze does and does not claim | 3 |
| [uv projects guide](https://docs.astral.sh/uv/guides/projects/) | What `uv init` generates, what to commit | 4 |
| [Open-Meteo docs](https://open-meteo.com/en/docs) | The forecast endpoint and `current=` | 5 |
| [requests quickstart](https://requests.readthedocs.io/en/latest/user/quickstart/) | `params=` and `raise_for_status()` | 5 |
| [Module:Location map/data/France](https://en.wikipedia.org/wiki/Module:Location_map/data/France) | The box that turned coordinates into the table's pixels | 6 |
| [Commons map](https://commons.wikimedia.org/wiki/File:France_location_map-Regions_and_departements-2016.svg) (Superbenjamin, CC BY-SA 4.0) | The map drawn on, and that it may be reused | 6 |
| [PROJ, equidistant cylindrical](https://proj.org/en/stable/operations/projections/eqc.html) | Why that image's proportions are the cosine correction | 6 |
| [uv with Jupyter](https://docs.astral.sh/uv/guides/integration/jupyter/) | `--with jupyter`, and what it does not record | 7 |

The three matplotlib examples were read from upstream source at the exact
installed tag, v3.11.1, because matplotlib.org refuses automated fetches.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Programming/TP - Python/TP1 - Environments and Packages.md`.

## Source material

The handout is by E. Foussard (UGA) and is **not redistributed here**: see
[NOTICE](../../../../../../NOTICE). It sits in `handout/`, the PDF beside the `.txt`
extraction that makes it greppable, and `.publishignore` keeps that whole directory
out of this copy. The code the handout provides is listed above and is
credited in NOTICE.
