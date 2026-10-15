# Lab5: From linear regression to CNNs in PyTorch

A first PyTorch lab, built up from familiar ground: baseball salaries predicted by least squares and the lasso, then by a two-layer network trained with a loop written out by hand, then image classification, a given convolutional network on FashionMNIST and one of one's own design on CIFAR-10.

## State

Done: the regression, the three questions on the training loop, the FashionMNIST training and the CIFAR-10 task, answered in the staff's notebook completed as the hand-in, executed once on the CPU build of PyTorch (about twelve minutes, nearly all of it the two image trainings), and an explained Quarto book of four chapters that shows the stored outputs and never retrains.

- Regression: on 53 held-out players the scaled lasso misses by 206.0 (thousand dollars) against 209.6 for least squares, zeroing 3 of 19 coefficients. The subject's cell needed two additions: the train/test split it never creates, and NumPy arrays for the later `torch.tensor` call.
- Training loop: the network's test MAE bottoms out at 173.7 at epoch 11, then drifts up; small experiments in the notebook show dropout making two train-mode passes disagree and `no_grad` removing the graph.
- FashionMNIST: the given network reaches 91.80 % test accuracy after 15 epochs.
- CIFAR-10: a three-block CNN with batch normalisation (620 810 parameters) reaches 78.61 %, stopped early at epoch 17; cats and birds are its weakest classes.

## Layout

- `solution/` holds the hand-in `Lab5-deep-learning.ipynb` (the staff's notebook, every blank filled, every question answered under its code, executed), the staff's `utilsDL.py` (the `Trainer` class), `data/hitters.csv`, and `seed.py`. The notebook downloads FashionMNIST and CIFAR-10 (about 420 MB) into `solution/data/` on its first run; the root `.gitignore` keeps everything there but `hitters.csv` out of git.
- `solution-explained/` holds the Quarto book: four chapters following the parts of the lab, plus `recap.json`.

## What the handout provides

The subject notebook, and the staff's files unpacked in `handout/`: the subject again, `utilsDL.py` and `Hitters.csv`, linked unchanged into `solution/` (the table as `data/hitters.csv`, the path the notebook reads). The two image datasets come from torchvision at run time. No solution was distributed.

## Running it

```bash
conda activate m1ai        # built by ../../../../environment/install-environments.sh
(cd solution && jupyter lab Lab5-deep-learning.ipynb)     # about 12 min on a CPU, downloads ~420 MB the first time
(cd solution-explained && quarto render)                  # the book, in _book/, from the stored outputs
```

Re-executing the notebook is slow, so it is run in Jupyter rather than with `nbconvert` in place; every seed is 2024, so a rerun prints the same numbers (the timings aside).

## Where the explanation lives

This folder holds code. The lab note is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 5 - Deep Learning/Lab 5 - Deep Learning.md`,
and the concepts under `S7/Introduction to AI/Deep Learning/`.

## Source material

The lab notebook and its training helper are by Nguyen Kim Thang (UGA) and are
not redistributed here: see [NOTICE](../../../../../../NOTICE). The subject sits in
`handout/`, the helper and the salary table in `solution/`, and `.publishignore`
keeps them out of this copy.
