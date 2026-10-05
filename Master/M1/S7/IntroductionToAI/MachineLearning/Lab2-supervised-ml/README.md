# Lab2: Supervised learning with SVMs and trees

A short SVM warm-up on synthetic blobs, then avalanche prediction from real
weather and snow data with SVMs, decision trees and random forests.

## State

All fourteen questions are answered in `Lab2-supervised-ml-solved.ipynb` at the
root, committed with its output: 8 figures, one clean run top to bottom, no
warnings left. Each question of the subject is followed by a markdown cell
holding the answer. Ran end to end in 10 s, kernel start included. Reviewed on
2026-10-03: the reading of the tree in question 10 was reversed and is corrected,
and three answers now quote checks printed by the notebook (see the record cells of the notebook). Every
random draw now uses the Machine Learning folder's shared `SEED` (`../seed.py`),
and every number below comes from that run.

Three results worth the detour:

- **The three-leaf tree flags cold afternoons, not the thaw.** Its splits are on
  standardised columns, so they have to be read back through the scaler: the root
  split lands on `16pm_temp <= 276.15 K`, which is **3.0 °C**, and the second asks
  whether there was any snow at all. Cold afternoons on a snowpack are 86 %
  avalanches; warm afternoons only 19 %, and half of them have no snow at all.
- **Specifying `gamma` badly is worse than not specifying it.** The subject's
  `gamma=0.001` scores 0.7688; sklearn's default `gamma="scale"` scores 0.8472 on
  the same split, and a small grid reaches 0.8889.
- **The forest does not overfit less — it keeps learning where the tree stalls.**
  At 100 leaves the train/test gap is comparable for both (+0.125 tree, +0.098
  forest), but the tree's test accuracy stops at its 40-leaf peak, 0.8603, while
  the forest's climbs to 0.8922 and then flattens. Extra capacity stops helping it
  rather than starting to hurt.

## What the handout provides

`handout/` holds everything the staff distributed: the subject notebook, their
own worked solution, the avalanche dataset, the two reference figures the subject
embeds, and the archive it all arrived in. Nothing provided sits outside it, so
one `.publishignore` rule covers the lot.

That grouping also repaired the subject's own image links: it embeds `svm.png`
resolved beside itself, and the file used to sit at the lab root.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab2-supervised-ml-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix — the
copy is what gets committed, `handout/` never changes:

```bash
cp handout/Lab2-supervised-ml.ipynb Lab2-supervised-ml-solved.ipynb
```

Note that the subject does not run as distributed: `plot_svm` calls
`plt.cm.get_cmap`, removed from matplotlib in 3.9.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 2 - Supervised ML/Lab 2 - Supervised ML.md`.

## Source material

The lab notebook, its official solution, the dataset it loads and the two
reference figures are by Nguyen Kim Thang (UGA) and are not redistributed here:
see [NOTICE](../../../../../../NOTICE). All of it lives in `handout/`, which
`.publishignore` keeps out of this copy.
