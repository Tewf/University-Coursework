# Lab2: SVMs, trees and forests on avalanche data

A toy two-class problem with three planted outliers shows what the penalty `C` of a linear SVM does to its margin. Then 2448 days of weather and snow measurements, half of them with an avalanche recorded, are classified with an RBF SVM (tuned over kernel, `gamma` and `C`), a three-leaf decision tree read back in physical units, deeper trees that overfit, and a random forest whose feature importances are interpreted.

## State

Done: the fourteen questions of the subject, in the staff's notebook completed as the hand-in and executed, and an explained Quarto book of five chapters. `C = 0.005` reproduces the reference figure; the hard-margin limit is reached between `C = 1` and `C = 10`. The SVM goes from 0.7688 with the subject's `gamma=0.001` to 0.8889 at `gamma=1`, `C=10` (picked on the test half, so optimistic); the default `gamma="scale"` already gives 0.8472. The three-leaf tree splits first on an afternoon temperature of 276.15 K (3.0 °C): cold afternoons on a snowpack are 86 % avalanches, warm afternoons 19 %. A single tree stalls at 0.8603 from 40 leaves while a forest climbs to 0.8922 and holds; the afternoon temperature leads the importances (0.299).

The subject notebook does not run as downloaded on the course environment (`plt.cm.get_cmap`, removed in matplotlib 3.9); the hand-in repairs it. Every random draw takes the seed shared by the Machine Learning labs.

## Layout

- `solution/` holds the hand-in `Lab2-supervised-ml.ipynb` (the staff's notebook, every blank filled and every question answered, executed), the files it reads, copied unchanged from `handout/` (`avalanche_data.csv`, `svm.png`, `svm0.png`), and `seed.py`, a copy of the Machine Learning labs' shared seed, so the notebook runs from this folder alone.
- `solution-explained/` holds the Quarto book: five chapters following the subject (its figures are drawn from the hand-in's tagged cells, re-run with `run_cells` from the shared explained tools) and `recap.json`.

## What the handout provides

The subject notebook, `handout/Lab2-supervised-ml.ipynb` (the archive's `Supervised.ipynb`, kept as downloaded), the staff's correction `handout/Lab2-supervised-ml-solution.ipynb`, the avalanche dataset `avalanche_data.csv`, the two reference figures `svm.png` and `svm0.png`, and the archive they came in, `as-downloaded.zip`.

## Running it

Every lab runs in `m1ai`, the M1 environment that
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace Lab2-supervised-ml.ipynb && cd ..   # the hand-in, executed (about 10 s)
cd solution-explained && quarto render                                                               # the book, in _book/
```

## Where the explanation lives

This folder holds code. The note for this lab is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 2 - Supervised ML/Lab 2 - Supervised ML.md`,
and the concepts it uses under `S7/Introduction to AI/Supervised Learning/`.

## Source material

The lab notebook, its official solution, the dataset it loads and the two
reference figures are by Nguyen Kim Thang (UGA) and are not redistributed here:
see [NOTICE](../../../../../../NOTICE). They sit in `handout/` and, for the
dataset and the figures, in `solution/`, and `.publishignore` keeps them out of
this copy.
