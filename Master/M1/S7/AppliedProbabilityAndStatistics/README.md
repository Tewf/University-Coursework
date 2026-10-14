# Applied Probability and Statistics

> [Lire en français](README.fr.md)

**Course:** Applied Probability and Statistics, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes (shared with the M1 Applied Mathematics)

Four practical sessions in Python, in Jupyter, from a first hour with numpy and
pandas to a Gaussian-vector forecast of temperatures over France. The 2026
edition moved the course from R to Python; each session comes as a PDF subject
and is handed in as a notebook. The exercise sheets, the short tests and the
training exam are worked on paper and are not here.

## The labs

| Folder | Problem | Solved with | Provided |
|---|---|---|---|
| [Lab0-first-steps-in-python/](Lab0-first-steps-in-python/) | A Python warm-up for R users: object types, vectorised code instead of loops, discrete random draws, a first DataFrame | numpy, pandas, `rng.choice`, `scipy.stats.poisson` | PDF, `data.zip` (two CSV) |
| [Lab1-descriptive-statistics-and-simulation/](Lab1-descriptive-statistics-and-simulation/) | Summaries and plots of one sample, four laws simulated against their densities, the law of large numbers and the central limit theorem seen | numpy, `scipy.stats`, matplotlib | PDF subject, PDF command reference |
| [Lab2-estimators-exponential-model/](Lab2-estimators-exponential-model/) | Limit theorems across four models, two estimators of the exponential rate compared by risk and limit law, exact and asymptotic confidence intervals | simulation, delta method, chi-square and normal quantiles | PDF subject, PDF command reference |
| [Lab3-kriging-surrogate-model/](Lab3-kriging-surrogate-model/) | A kriging surrogate of a building energy simulator from 1000 EnergyPlus runs: likelihood fit of range and nugget, validation on held-out runs, active learning by the kriging variance | Gaussian process regression, concentrated likelihood, maximin Latin hypercube | notebook, `out_py.csv` |

Each subject came first as a PDF and then as a notebook to complete; both are in `handout/`. Lab 3's notebook brought a new subject, so last year's Lab 3 (temperatures over France) and its Python port moved to `past-year-in-r/`.

## Setting up

One conda environment, declared in [environment.yml](environment.yml), which is
also the Jupyter kernel every notebook and book names:

```bash
conda env create -f environment.yml
conda activate m1ai-applied-stats
python -m ipykernel install --user --name m1ai-applied-stats
```

The hand-in is the staff's notebook, completed and executed in place; Quarto renders the explained book:

```bash
cd Lab1-descriptive-statistics-and-simulation/solution && jupyter nbconvert --to notebook --execute --inplace TP1.ipynb && cd ../..   # the hand-in, executed
cd Lab1-descriptive-statistics-and-simulation/solution-explained && quarto render   # the book, in _book/, served by the site
```

## Folder Structure

Each lab keeps what the staff handed out in `handout/` (the PDF subject and the notebook, a
`.txt` extraction so it greps, the command reference, the data archive). The
datasets sit in `solution/`, where the code reads them. `.publishignore`
withholds all of it, so what a folder shows on GitHub is my work and nothing
else: a README saying what it asks, in my words, the hand-in and the book.

```
AppliedProbabilityAndStatistics/
|-- environment.yml              <- the one conda environment, also the kernel
|-- past-year-in-r/              <- the 2025 edition, in R Markdown: kept as reference, not maintained
|-- Lab0-first-steps-in-python/
|   |-- handout/                 <- the PDF subject and data.zip
|   |-- README.md                <- the ask in my words
|   |-- solution/                <- the hand-in: TP0.ipynb completed, the lab0/ package it calls, the two CSV
|   |-- solution-explained/      <- the Quarto book that solves it again, section by section
|-- Lab1-descriptive-statistics-and-simulation/
|-- Lab2-estimators-exponential-model/
|-- Lab3-kriging-surrogate-model/
|   |-- solution/                <- the hand-in TP3.ipynb, the lab3/ package, its tests and out_py.csv
```

`solution/` is what a teacher receives: the staff's notebook with every blank
filled and every question answered, executed, and beside it the code in a small
package (one module per exercise, each public function with its contract) that
the notebook calls. `solution-explained/` is a Quarto book, laid out like a LaTeX report (one
folder per section), that explains the same code to an early junior: what is
asked, what is done and why, the function shown from the package and run, a
figure that reads itself, and a last chapter copied from the course notes.

## Where the explanations live

Not here. The concepts each lab needs — probability spaces, real random
variables, simulation of random variables, random vectors and conditional
expectation, parameter estimation, the law of large numbers and the central
limit theorem — are written up in a separate Obsidian vault, one note per
concept, alongside the lecture slides they come from, the exercise sheets, the
tests and the textbooks. Each book names the note that owns an idea instead of
re-teaching it, and its recap chapter copies the handful of pieces worth
keeping at hand. A comment here that starts teaching theory belongs in that
note instead.

## Source material

The subjects, the official solution and the datasets are **not redistributed
here**: see [NOTICE](../../../../NOTICE). They stay with the work on the private side in each lab folder
and `.publishignore` keeps them out of this copy. What is committed is the
work written against them.
