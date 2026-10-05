# Lab1: Classifier performance evaluation

Three classifiers and three baselines on the breast-cancer dataset, scored and ranked with scikit-learn's evaluation metrics.

## State

All eleven questions are answered in `Lab1-performance-evaluation-solved.ipynb`
at the root, committed with its output: nine figures, and one `UndefinedMetricWarning`
left in place rather than silenced, because question 5 is about it. Each question
of the subject is followed by a markdown cell holding the answer, so the reasoning
sits beside the number it came from. Every random draw (the 70/30 split, the
tree, the coin-flip baseline, both cross-validation splitters) is seeded from the
Machine Learning labs' one shared `SEED = 2024` in `../seed.py`, so a rerun prints the
same numbers; two full runs gave identical outputs. Question 9 still measures what
the split is worth, over ten seeded splits: the logistic AUC moves by 0.0189.
Reviewed on 2026-10-03, when four answers were corrected (see the record cells of the notebook), then
brought in line with the seeded run on 2026-10-04, and rerun on the shared seed the
same day.

Logistic regression wins, which is the answer to question 8: AUC 0.988 against
0.941 for 3-NN and 0.922 for an unpruned tree. Two findings are worth the detour:

- **The two constant baselines draw the same ROC curve** — two points, the
  diagonal, AUC exactly 0.5 — although accuracy, precision and recall call them
  opposites. A constant score induces no ranking, and a ROC curve sees nothing
  else. Meanwhile "always cancer" scores F1 0.756, which is the case for always
  quoting a baseline next to a metric.
- **Stratifying the folds cuts the imbalance roughly seven-fold.** Over ten folds
  at the same seed, the largest train-test gap in positive ratio falls from 0.112
  to 0.015, and the fold test ratios tighten from 0.526-0.702 onto 0.614-0.632.

One correction to the subject, recorded in the notebook: `dataset.target_names` is
`['malignant' 'benign']`, so class 1 is the *benign* one, and the 62.7 % are benign
tumours. No number changes, since the metrics only need a fixed positive class, but
the baseline the subject calls "always cancer" in fact always answers "harmless".

## What the handout provides

`handout/` holds the subject notebook and the staff's own worked solution. The
dataset itself is scikit-learn's bundled breast-cancer set, so nothing else is
provided.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab1-performance-evaluation-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix — the
copy is what gets committed, `handout/` never changes:

```bash
cp handout/Lab1-performance-evaluation.ipynb Lab1-performance-evaluation-solved.ipynb
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 1 - Performance Evaluation.md`.

## Source material

The lab notebook and its official solution are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). Both sit in
`handout/`, and `.publishignore` keeps that directory out of this copy.
