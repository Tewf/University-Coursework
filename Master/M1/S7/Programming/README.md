# Programming

> [Lire en français](README.fr.md) · [Open on the site ↗](https://tewf.github.io/University-Coursework/Master/M1/S7/Programming/)

**Course:** Programming, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes
**Instructor:** E. Foussard, with J. Perier-Camby on Python TP3

Twelve practicals across two languages and one project. Python for tooling and
data, C++ for the machinery underneath, then a bridge between the two.

## What You'll Learn

- Build and reproduce Python environments with venv, pip, uv and conda
- Treat images as Numpy arrays: padding, convolution, blurring, edge detection
- Write command-line tools that walk a filesystem and hash what they find
- Compile C++ with CMake under `-Wall -Wextra -Wpedantic -Werror`, and test it with Google Test
- Manage memory in C++: destructors, copy semantics, and smart pointers
- Implement the STL iterator contract by hand, then make it generic with templates
- Share state between threads: mutexes, condition variables and atomics
- Expose C++ to Python with pybind11

## TP Overview

### Python

| TP | Topic | Folder |
|----|-------|--------|
| TP1 | Virtual environments, pip, uv, notebooks | [Python/TP1-environments/](Python/TP1-environments/README.md) |
| TP2 | Images as Numpy arrays, convolution, edge detection | [Python/TP2-image-processing/](Python/TP2-image-processing/README.md) |
| TP3 | A command-line tool that finds duplicate files | [Python/TP3-cli-tool/](Python/TP3-cli-tool/README.md) |
| TP4 | The `logging` module, then a logger of your own | [Python/TP4-logger/](Python/TP4-logger/README.md) |

### C++

| TP | Topic | Folder |
|----|-------|--------|
| TP1 | First programs, CMake, Boost, Google Test | [C++/TP1-first-programs/](C++/TP1-first-programs/README.md) |
| TP2 | C++ without objects: a 2D vector as free functions | [C++/TP2-without-objects/](C++/TP2-without-objects/README.md) |
| TP3 | The same vector, now a class | [C++/TP3-custom-vectors/](C++/TP3-custom-vectors/README.md) |
| TP4 | Object-oriented programming and graphs | [C++/TP4-oop-graphs/](C++/TP4-oop-graphs/README.md) |
| TP5 | Subsets, iterators | [C++/TP5-subsets/](C++/TP5-subsets/README.md) |
| TP6 | Templates | [C++/TP6-templates/](C++/TP6-templates/README.md) |
| TP7 | Concurrent programming | [C++/TP7-concurrency/](C++/TP7-concurrency/README.md) |
| TP8 | Interoperability: binding C++ to Python with pybind11 | [C++/TP8-interoperability/](C++/TP8-interoperability/README.md) |

### Project

[Project-TSPSolver/](Project-TSPSolver/README.md) solves the Travelling Salesman
Problem, exactly with Held-Karp and then approximately, and measures one against
the other.

## Prerequisites

Python and one compiled language. The C++ side assumes no prior C++, but it does
assume you have met pointers before: `C++/reference/` holds the course's own note
on pointers and references.

## Setting up

The Python side runs in `m1ai`, the M1 environment, declared in
[`Master/M1/environment/`](../../environment/README.md), which builds it from locks,
the same on every machine:

```bash
../../environment/install-environments.sh m1ai   # once per machine
conda activate m1ai
```

That environment also registers itself as the Jupyter kernel
*Python (m1ai)*, which is what TP1 question 7 asks for.

The C++ side takes its libraries from `apt`, so CMake's `find_package()` finds
them in `/usr` like any system library:

```bash
sudo apt install libboost-all-dev libgtest-dev
```

Every C++ TP's `solution/` starts from the same template, `C++/template/`
(`cpp`, or `cpp-python` for TP8, whose pybind11 comes from the conda
environment): library in `src/`, headers in `include/`, one program per file
in `apps/`, tests in `tests/`, and the handout's provided files, when there
are any, moved into those folders, `solution/from-provided-files.md` saying
which went where.

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan: same words
ctest --preset debug
./build/debug/main                                     # one program per file in apps/
```

**A fresh solution is expected to fail its first build.** The template compiles
with `-Wall -Wextra -Wpedantic -Werror`, and the provided sources are stubs that
`throw std::runtime_error("Not implemented yet")`, so every unused parameter is
an error until you implement the function. That is the exercise, not a broken
setup.

## Folder Structure

Every practical has the subject in `handout/`, the work in `solution/`, and the
explained book in `solution-explained/`, which shows and runs the code of
`solution/` question by question. What the handout came with varies, and each
TP README says where it went: C++ TP1, TP2 and TP8 keep the archive beside its
untouched unpacking in `provided-files/`, and their `solution/from-provided-files.md`
says where each file was copied; Python TP1 and TP2 keep the archive
(`provided-files.zip`, `sample_images.zip`) beside the README, unpacked into
`solution/`; the other practicals came with the subject alone. A C++ `solution/`
is a CMake project on the template; a Python `solution/` is plain modules and
their tests.

```
Programming/
|-- Python/
|   |-- TP1-environments/
|   |   |-- handout/         <- the subject PDF beside its .txt extraction
|   |   |-- README.md        <- what it asks, what it provides, how to run it
|   |   |-- provided-files.zip   <- the handout's meteo.py, as downloaded
|   |   |-- solution/        <- the work: venv-and-pip/ (meteo.py completed), WeatherMapApp/
|   |   |-- solution-explained/  <- the Quarto book that walks through it
|   |-- TP2-image-processing/ ... TP4-logger/
|-- C++/
|   |-- cmake-template/      <- the course's CMake skeleton as handed out, beside its zip
|   |-- template/            <- the two templates every C++ solution starts from
|   |-- notebook-helpers.hpp <- what each C++ book needs from the xeus-cpp kernel
|   |-- reference/           <- the course note on pointers and references
|   |-- TP1-first-programs/
|   |   |-- handout/         <- the subject
|   |   |-- provided-files/  <- the handout's code, untouched, beside its zip
|   |   |-- solution/        <- the work, on the template
|   |   |-- solution-explained/  <- the Quarto book that walks through it
|   |-- TP2-without-objects/ ... TP8-interoperability/
|-- Project-TSPSolver/       <- the project, and the TSPLIB instances
```

`handout/` is withheld from the public copy everywhere: the subjects are not mine to republish.

## Tools & Libraries

| Tool | Used in | For |
|------|---------|-----|
| conda | all Python TPs | the one declared environment |
| venv, pip, uv | TP1 Python | the subject of the practical itself |
| Numpy, Pillow | TP2, TP3 Python | images as arrays |
| click, tqdm | TP3 Python | the command-line tool |
| CMake | all C++ TPs | building, testing, and the warning flags |
| Boost, Google Test | C++ TP1 onward | utilities and unit tests |
| pybind11 | C++ TP8 | exposing C++ to Python |

## How the code here is written

Clean, reusable, and commented so it survives being lifted into another project.
Beyond that, one rule governs: **easy to read, and efficient in effort.** Code
reads obviously on first pass, effort stops where more polish buys less than it
costs, and every non-obvious choice carries its reference *and* the trail that
found it, so it can be rechecked rather than taken on trust.

Explanations of the concepts themselves live in a separate Obsidian vault, not
here: a comment that starts teaching theory belongs in the note instead.

## Source material

The TP subjects, and the code provided with them, are **not redistributed
here**: see [NOTICE](../../../../NOTICE). They stay with the work on the private side, 
alongside a `.txt` extraction that makes them greppable, and `.publishignore` keeps
them out of this copy. What is committed is my own work.
