# Lab4: Regularized regression for IBD prediction

Predicting a patient's inflammatory-bowel-disease status from gut-microbe
abundances, where descriptors outnumber patients roughly five to one.

## State

All nine graded questions are answered in `Lab4-regularization-solved.ipynb` at
the root, committed with its output, plus a short optional tenth on other
classifier families. Each question of the subject is answered in a short markdown cell
under its code, the way the staff's Lab 2 solution answers them. Reviewed on
3 October: the L1 models now ask for their penalty with `l1_ratio=1`, since
`penalty="l1"` is deprecated in scikit-learn 1.9 and filled the output with
warnings (same coefficients, checked), and the answers missing under questions
1, 2, 3, 5, 8 and the optional tenth were added. Ran end to end in 9 s.

`handout/Lab4-regularization-solution.ipynb` answers the same questions in the
staff's idiom, carrying their authoring markers — `#!remove_last!` where the
subject's line held a partial statement, `#*!! correction !!*` where it held none
— and keeping the subject's own spellings, so the subject could be regenerated
from it. **It is written here, not distributed by the teaching team**, which
shipped this lab without one.

The root notebook is the same analysis rewritten to this repo's conventions:
correlating a matrix against the target, sweeping a decision threshold, scoring a
model in cross-validation and ranking coefficients are each a named function with
a contract, so they lift into another project unchanged. The two reach the same
figures throughout — 0.768 and 0.745 for the one-species baseline, 0.758 then
0.768 on the held-out half, 1632 descriptors against 108, C = 0.1, 61 species —
which is checked rather than claimed.

Three things the run settles:

- **One species is already a strong baseline.** Thresholding *Actinobacteria*,
  the species question 2 picks out, gives 0.768 accuracy and 0.745 AUC on the
  held-out half. Question 3 has to reuse that species, and the plot is what proves
  it: re-deriving the most correlated species on the train half instead lands on a
  sparse *Clostridiales* whose best threshold is the second point of the grid, so
  the accuracy-against-threshold curve collapses to a drop and a flat line and the
  hill the question asks you to read disappears. The baseline stays mildly
  optimistic even so, because question 2 chose S while seeing every patient.
- **Plain logistic regression does not beat it.** 0.723 in cross-validation
  against that 0.768, while scoring 1.000 on the training fold. With p about
  eight times n on the train half, all 1632 descriptors are fitted noise.
- **L1 is the result the lab is built around.** Test accuracy 0.768 using 108
  descriptors instead of 1632. Sweeping C, the curve peaks at C = 0.1, where a
  refit on the full dataset keeps 61 species and the most negative coefficients
  are butyrate producers (*Roseburia*, *Butyrivibrio*).

## What the handout provides

`handout/` holds the subject notebook and, beside it, a solution written locally
in the staff's idiom, since the teaching team distributed none for this lab. The
lab root also carries the microbial-abundance table, the status labels, and the
archive they were unpacked from.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab4-regularization-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix — the
copy is what gets committed, `handout/` never changes:

```bash
cp handout/Lab4-regularization.ipynb Lab4-regularization-solved.ipynb
```

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 4 - Regularization/Lab 4 - Regularization.md`.

## Source material

The lab notebook and the dataset it loads are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). `handout/`
and the dataset both stay with the work on the private side, and `.publishignore` keeps them out of
this copy.
