# Lab1: Evaluating a classifier on the breast-cancer data

Three classifiers (3 nearest neighbours, a decision tree, a logistic regression) and three predictors that ignore the data (a coin flip, "always 1", "never 1") are scored on scikit-learn's breast-cancer table in several ways: the four scores computed at one threshold, ROC curves and their area, the variation from one random split to another, and the class balance inside plain and stratified cross-validation folds.

## State

Done: the eleven questions of the subject, in the staff's notebook completed as the hand-in and executed, and an explained Quarto book of five chapters. Logistic regression wins with an AUC of 0.988, against 0.941 for 3-NN and 0.922 for the tree. The two constant baselines draw the same ROC curve, the diagonal, although "always 1" reaches an F1 of 0.756. Over ten seeded splits the logistic AUC moves by 0.0189, as much as the gap between 3-NN and the tree. Stratified folds cut the largest train-test gap in positive ratio from 0.112 to 0.015.

Label 1 of this dataset is *benign*, not cancer (`target_names` is `['malignant' 'benign']`): no number changes, but the baseline the subject calls "always cancer" always answers benign. Every random draw takes the seed shared by the Machine Learning labs, so a rerun prints the same numbers.

## Layout

- `solution/` holds the hand-in `Lab1-performance-evaluation.ipynb` (the staff's notebook, every blank filled and every question answered, executed) and `seed.py`, a copy of the Machine Learning labs' shared seed, so the notebook runs from this folder alone.
- `solution-explained/` holds the Quarto book: five chapters following the subject (its figures are drawn from the hand-in's tagged cells, re-run with `run_cells` from the shared explained tools) and `recap.json`.

## What the handout provides

The subject as a notebook, `handout/Lab1-performance-evaluation.ipynb`, and the staff's correction beside it, `handout/Lab1-performance-evaluation-solution.ipynb`. The data is scikit-learn's bundled breast-cancer set, so nothing else is provided.

## Running it

Every lab runs in `m1ai`, the M1 environment that
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace Lab1-performance-evaluation.ipynb && cd ..   # the hand-in, executed
cd solution-explained && quarto render                                                                        # the book, in _book/
```

## Where the explanation lives

This folder holds code. The note for this lab is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 1 - Performance Evaluation.md`,
and the concepts it uses under `S7/Introduction to AI/Model Evaluation/`.

## Source material

The lab notebook and its official solution are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). Both sit in
`handout/`, and `.publishignore` keeps that directory out of this copy.
