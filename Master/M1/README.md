# M1 Artificial Intelligence

> [Lire en français](README.fr.md)

First year of the [Master of Artificial Intelligence](https://m-ai.imag.fr/) at
Université Grenoble Alpes, jointly delivered by UFR IM²AG and Ensimag
(Grenoble INP). Every M1 course is compulsory, so the folders below fill in the
order the semesters are taught.

## Semester 7

| Course | Topic | Languages | Folder |
|--------|-------|-----------|--------|
| Programming | Python tooling and data, C++ and CMake, pybind11 interop, a TSP solver | Python, C++ | [S7/Programming/](S7/Programming/README.md) |
| Algorithmic Problem Solving | Divide and conquer, dynamic programming, flows and cuts, spanning trees, approximation; four APP projects solved, APP1 on a C skeleton and APP2 to APP4 in Python | C, Python | [S7/AlgorithmicProblemSolving/](S7/AlgorithmicProblemSolving/README.md) |
| Introduction to AI | Seven machine-learning notebooks from model evaluation to recurrent networks; Datalog and constraint programming | Python | [S7/IntroductionToAI/](S7/IntroductionToAI/README.md) |
| Applied Probability and Statistics | Simulation, estimators, Gaussian vectors and kriging, in Jupyter notebooks | Python | [S7/AppliedProbabilityAndStatistics/](S7/AppliedProbabilityAndStatistics/README.md) |
| Operations Research | Linear and integer programming, duality, branch and bound, constraint programming; 37 Caseine exercises in OPL and pychoco | OPL, Python | [S7/OperationsResearch/](S7/OperationsResearch/README.md) |
| Data Acquisition, Processing and Mining for AI | Pulling data from a live API, cleaning and exploring it, and mining it for something interpretable; weekly labs and a paired project marked out of 20 | Python | [S7/DataAcquisitionProcessingAndMiningForAI/](S7/DataAcquisitionProcessingAndMiningForAI/README.md) |
| Logic for Artificial Intelligence | The Horn fragment and chaining, DPLL and CDCL, local search and the complexity boundary around SAT; a DPLL solver measured against Z3 | Python | [S7/Logic/](S7/Logic/README.md) |

## Semester 8

Not started.

## Projects done with a partner

The TSP solver and the data-mining project are each done with a partner, in a
repository of its own that the folder here joins as a git subtree; each
folder's README names its authors.

## Runtimes

Two conda environments run all of M1's Python, declared and locked once in
[environment/](environment/README.md): `m1ai` for every course but one, and
`operations_research`, kept apart because two of its solver libraries clash with
one of Intro to AI's. `environment/install-environments.sh` builds both, from
locks, identically on the laptop and the Ensimag lab machines. `m1ai` keeps the
Data Acquisition staff's version pins and answers to their kernel name, `datacq`.
The C++ side takes Boost and Google Test from `apt`; see
[S7/Programming/README.md](S7/Programming/README.md). Algorithmic Problem Solving
needs `gcc` and `make` for APP1's skeleton, and Python for APP2 to APP4, beyond that. A hand-in written as a `.qmd` (the 2025
Lab 3 port is the last one) renders to its notebook with
[render_handin.py](render_handin.py), which also drops this machine's kernel path
from it.

