# Lab5: From linear regression to CNNs in PyTorch

Hitters salaries by linear and Lasso regression, then a hand-written PyTorch
training loop, first on FashionMNIST and then on CIFAR-10.

## State

All six questions are answered in `Lab5-deep-learning-solved.ipynb` at the
root, committed with its output, each in a markdown cell under the question it
answers. Ran top to bottom on the CPU build of PyTorch in 12 minutes,
nearly all of it the two CNN trainings (242 s and 466 s); every seed is the
shared `SEED` of `../seed.py`, so a rerun prints the same numbers.

- **Regression.** On 53 held-out players the scaled Lasso misses by 206.0
  (thousand dollars) against 209.6 for plain least squares, zeroing 3 of 19
  coefficients. Two given lines needed help: `X` must be a NumPy array for the
  later `torch.tensor` call, and the subject never creates the train/test split.
- **The training loop.** Small cells show the three answers instead of only
  stating them: dropout makes two train-mode passes disagree, the test error
  bottoms out at epoch 11 and then drifts up, and `no_grad` removes the graph.
- **FashionMNIST.** The given network reaches 91.80% test accuracy.
- **CIFAR-10.** A three-block CNN with batch normalisation reaches 78.61%.

## What the handout provides

`handout/` holds the subject notebook only. The lab root also carries a
training-and-plotting helper module, a `data/` folder with the Hitters salary
table, and the archive it was unpacked from; the notebook downloads
FashionMNIST and CIFAR-10 into `data/` on first run (about 250 MB). Those
downloads are **not** covered by `.gitignore` yet; only `data/hitters.csv` is
meant to be tracked.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab5-deep-learning-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix — the
copy is what gets committed, `handout/` never changes:

```bash
cp handout/Lab5-deep-learning.ipynb Lab5-deep-learning-solved.ipynb
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 5 - Deep Learning/Lab 5 - Deep Learning.md`.

## Source material

The lab notebook and its training helper are by Nguyen Kim Thang (UGA) and are
not redistributed here: see [NOTICE](../../../../../../NOTICE). `handout/` and
the helper both stay with the work on the private side, and `.publishignore` keeps them out of this copy.
