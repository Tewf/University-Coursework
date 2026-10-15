# Introduction to AI

> [Lire en français](README.fr.md)

**Course:** Introduction to AI, M1 Artificial Intelligence, Semester 7, Université Grenoble Alpes
**Teaching staff:** Nguyen Kim Thang (machine learning), Sylvain Bouveret (symbolic AI)

Two halves and nine labs. The machine-learning half runs from model evaluation
to recurrent networks in seven notebooks; the symbolic half writes logic
programs in Datalog and constraint models in OR-Tools. Every lab is a
notebook or a script to complete, so every lab has a folder here.

## The labs

| Folder | Problem | Solved with | Provided |
|---|---|---|---|
| [MachineLearning/Lab1-performance-evaluation/](MachineLearning/Lab1-performance-evaluation/) | Six predictors on the breast-cancer data, compared by accuracy, precision, recall, F1, ROC and AUC | scikit-learn metrics | subject, official correction |
| [MachineLearning/Lab2-supervised-ml/](MachineLearning/Lab2-supervised-ml/) | A linear SVM on synthetic blobs, then avalanche prediction from weather and snow data | SVM, the soft margin `C` | subject, official correction, `avalanche_data.csv`, two figures |
| [MachineLearning/Lab3-unsupervised-learning/](MachineLearning/Lab3-unsupervised-learning/) | k-means on the digits images, then PCA and t-SNE | clustering, AMI, silhouette | subject, official correction |
| [MachineLearning/Lab4-regularization/](MachineLearning/Lab4-regularization/) | Predict the IBD status of 396 patients from 1939 gut-microbe abundances, p far above n | regularisation | subject, `gut_abundances.tsv`, `ibd_status.lst` |
| [MachineLearning/Lab5-deep-learning/](MachineLearning/Lab5-deep-learning/) | Hitters salaries by linear regression and Lasso, then a two-layer network in PyTorch | `nn.Module`, a hand-written training loop | subject, `utilsDL.py`, `data/hitters.csv` |
| [MachineLearning/Lab6-fine-tuning/](MachineLearning/Lab6-fine-tuning/) | Fine-tune a ResNet18 pretrained on ImageNet for object detection on VOC images | transfer learning | subject only |
| [MachineLearning/Lab7-recurrent-networks/](MachineLearning/Lab7-recurrent-networks/) | Predict humidity from the CUBEMS building data, windows of past steps in, future steps out | RNN, LSTM | subject, `utils.py`, `data.csv` |
| [SymbolicAI/Lab1-datalog/](SymbolicAI/Lab1-datalog/) | A 45-rule loan knowledge base, a Game of Thrones family tree, train connections and shortest journeys | pyDatalog | subject, rule base, `familyTree.py`, `test-pyDatalog.py`, `got.csv`, `trains.csv` |
| [SymbolicAI/Lab2-constraint-programming/](SymbolicAI/Lab2-constraint-programming/) | N-queens, a Sudoku solver, a cryptarithmetic solver, family queries as a CP model | Google OR-Tools | subject, `got.csv` |

Three things to know before opening one:

- **Lab 5 reads `data/hitters.csv`**, lowercase and in a subfolder, while the
  staff ship `Hitters.csv`; `solution/data/hitters.csv` is a link to
  `handout/Hitters.csv`, placed where cell 4 looks for it. The same notebook downloads FashionMNIST and CIFAR10 into
  `data/`, which is why that directory is gitignored whole.
- **Lab 6 came in two parts.** The first bundle held only the notebook, which
  imports `model.py` and `utils.py` and loads `data/*.pt`; the helpers came
  later and sit in `handout/`, and the VOC tensors (8.2 GB, gitignored) in
  the lab's `data/`. The lab is not started.
- **`familyTree.py` is a starter you add predicates to** (questions 8 to 11).
  The pristine file stays as provided in `handout/`, and `solution/` links to it; the work goes in a module of its own
  that imports it, so the staff's file is never committed as if it were mine.

## Setting up

Every lab runs in `m1ai`, the M1 environment, declared in
[`Master/M1/environment/`](../../environment/README.md), which builds it from locks,
the same on every machine:

```bash
../../environment/install-environments.sh m1ai   # once per machine
conda activate m1ai
```

The completed notebook of each machine-learning lab sits in its `solution/`
folder, next to the staff data and helpers it reads, and runs from there:

```bash
cd MachineLearning/Lab2-supervised-ml/solution
jupyter lab Lab2-supervised-ml.ipynb
```

Each lab's explanation is a Quarto book in `solution-explained/`, rendered from
that folder:

```bash
cd MachineLearning/Lab2-supervised-ml/solution-explained
quarto render
```

The subject in `handout/` is the staff's and stays as it was given.

## Folder Structure

Each lab keeps what the staff handed out in `handout/` — subject, official
correction when one exists, a `.txt` extraction of any PDF so it greps, and the
datasets and figures the notebook reads. The completed work sits in `solution/`:
the subject completed under its own name, run from there, with `seed.py` and the
staff data it reads. `solution-explained/` holds the Quarto book that explains it.
A lab not yet taken up keeps only its subject in `handout/`.

What a folder shows on GitHub is then my work and nothing else: a README saying
what it asks in my words, the completed `solution/` notebook, and its
`solution-explained/` book.

```
IntroductionToAI/
|-- MachineLearning/
|   |-- seed.py                  <- master copy; each solution/ holds its own
|   |-- Lab1-performance-evaluation/
|   |   |-- handout/             <- subject, official correction
|   |   |-- solution/            <- my notebook, executed; seed.py + staff data
|   |   |-- solution-explained/  <- Quarto book, rendered in _book/
|   |   |-- README.md            <- the ask in my words
|   |-- Lab2-supervised-ml/
|   |   |-- handout/             <- + avalanche_data.csv, svm.png, svm0.png,
|   |   |                           everything given, unpacked
|   |   |-- solution/
|   |   |-- solution-explained/
|   |-- ... Lab7-recurrent-networks/
|-- SymbolicAI/
|   |-- Lab1-datalog/
|   |   |-- handout/             <- subject, Datalog-Rules.pdf, both as .txt too,
|   |   |                           familyTree.py test-pyDatalog.py got.csv trains.csv
|   |   |-- solution/            <- one script per group of questions + staff files
|   |   |-- solution-explained/  <- Quarto book, one chapter per exercise
|   |-- Lab2-constraint-programming/
```

## Where the explanations live

Not in the code. Each lab's book in `solution-explained/` explains that lab;
the concepts each lab needs — evaluation metrics, SVMs, clustering,
regularisation, gradient descent and backpropagation, recurrent networks,
propositional and first-order logic, Datalog, constraint propagation — are
written up in a separate Obsidian vault, one note per concept, alongside the
lecture slides they come from, the exam papers and the textbooks. Each lab
there maps its questions to the concepts they need. A comment here that starts
teaching theory belongs in that note instead.

## Source material

The subjects, the official corrections, the helper modules and the datasets
are **not redistributed here**: see [NOTICE](../../../../NOTICE). They stay with the work on the private side
in each lab folder and `.publishignore` keeps them out of this copy. What
is committed is the work written against them.
