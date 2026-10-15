# The M1 Python environments

Two conda environments run every piece of M1 Python in this repository, and they
are built from locks, so the laptop and the Ensimag lab machines get the same
packages, built the same way.

| Env | Jupyter kernel | Serves |
|---|---|---|
| `m1ai` | `m1ai`, plus `xcpp20` for C++ cells | Applied Probability and Statistics, Data Acquisition, Introduction to AI, Logic, Programming, Algorithmic Problem Solving |
| `operations_research` | `operations_research` | Operations Research |

Both use Python 3.12 from conda-forge. The APS animations are rendered by Manim,
from the separate `manim` env that the studio tooling owns. That env is not part
of the coursework setup.

## Set up a machine

On any Linux x86-64 machine (the laptop, an Ensimag lab PC, a new laptop):

```bash
git clone git@github.com:Tewf/University-Coursework-private.git University-Coursework   # or git pull
cd University-Coursework/Master/M1/environment
./install-environments.sh
```

The script installs Miniforge into `~/miniforge3` if it finds no conda. No root is
needed. It then builds each env from its lock and registers the kernels for your
user. Running it again rebuilds an env to match its lock exactly, which is how a
second machine catches up after the locks change.

Two things stay per machine and are not in git: the root `.env` (copy
`.env.example`), and, for the C++ TPs, Boost and Google Test from the system
(`sudo apt install libboost-all-dev libgtest-dev`; the lab PCs already provide
them or need a request to the admins, since students have no root).

## The files

| File | Role |
|---|---|
| `<env>.yml` | The declaration: what the env needs and why. Edited by hand. |
| `<env>.conda.lock` | conda's explicit list of every package URL and md5. Generated. |
| `<env>.pip-requirements.txt` | Every package pip installs, pinned. Generated. |
| `install-environments.sh` | Builds the envs from the two locks. |
| `lock-environments.sh` | Writes the two locks from the env installed here. |
| `check-environments.sh` | Imports everything and runs each solver once; the install ends with it. |

The `.yml` says what is wanted and the locks say what was built. Installing from
the locks skips the solver entirely, so two machines cannot end up with
different versions, as a `conda env create -f` run a month apart can.

## Change what an env holds

```bash
# 1. edit m1ai.yml, with a comment saying which course needs the package
conda env update --name m1ai --file m1ai.yml --prune
./lock-environments.sh m1ai
git add m1ai.yml m1ai.conda.lock m1ai.pip-requirements.txt
git commit
```

On the other machine, after `git pull`, run `./install-environments.sh m1ai`. A
new course (S8, an M2 module) adds its packages to `m1ai.yml` the same way. It
gets an env of its own only when a package conflicts with one already there, as
Operations Research's did.

## Why two envs and not one

pip's `ortools` (Intro to AI, symbolic lab 2) and `highspy` (Operations Research's
PuLP checks) each bundle a `libhighs.so.1` with the same name and incompatible
symbols. Whichever is imported second fails with an `undefined symbol` error, in
either order. This was measured on 2026-10-15 with ortools 9.15 and highspy 1.15.1.
conda-forge's `ortools-python` would share one HiGHS, but it stops at version 9.6.
PuLP's `HiGHS_CMD` would avoid the library, but `check_cocktail.py` reads HiGHS's
ranging through `highspy`. So Operations Research keeps its own small env.

## One import order to respect

In a single Python process, import `ortools` before `torch`. Once conda's
libtorch is loaded, its protobuf and abseil replace the copies OR-Tools bundles,
and CP-SAT segfaults inside `solve()`. The other order works for both. No M1
notebook imports both today; `m1ai.yml` has the details.

## The GPU

`m1ai` carries the CUDA 12.9 build of PyTorch. On the laptop it uses the RTX 4060.
On a machine without an NVIDIA driver, `torch.cuda.is_available()` is `False`
and everything runs on the CPU, from the same install. CUDA 12.9 needs NVIDIA
driver 525 or newer. Write device-agnostic code, as the labs already do:

```python
device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
```

`m1ai` takes about 12 GB on disk, 4.9 GB of it the CUDA libraries a CPU build
would not have (measured 2026-10-15). On a lab PC with a tight home quota, build
it outside the home folder:
`MINIFORGE_PREFIX=/path/with/space ./install-environments.sh`. Ensimag's GPU VMs
(`vmgpuXXX`, see `../S7/IntroductionToAI/MachineLearning/ensimag-gpu-access.txt`)
are a third route for heavy training.

## What this replaced (2026-10-15)

Before, every course had its own `environment.yml` and env: `m1ai-applied-stats`,
`m1ai-intro-ai`, `m1ai-logic`, `m1ai-programming` and `datacq`. Each one was a
subset of `m1ai`, so they were removed together with their kernels. The 3.11 pin
Intro to AI carried for pyDatalog was dropped, because pyDatalog runs on 3.12.
`m1ai` keeps the Data Acquisition staff's exact version pins, so it can stand in
for the `datacq` env their handout creates.
