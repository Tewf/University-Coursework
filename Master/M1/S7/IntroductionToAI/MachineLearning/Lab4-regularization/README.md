# Lab4: A sparse logistic regression for IBD

Guessing whether a patient has inflammatory bowel disease from the microbes found in a stool sample: 396 patients, 1939 abundance columns. The lab goes from a threshold on the single most correlated column, to a logistic regression on every column scored by cross-validation, to an L1-penalised one whose strength is tuned, and reads which microbes the final model keeps.

## State

Done: the nine questions and the optional tenth, answered in the staff's notebook completed as the hand-in, executed (about 10 s), and an explained Quarto book of six chapters. One column, *Actinobacteria*, thresholded at about 5 %, is right for 0.753 of the held-out half (AUC 0.794), against 0.621 for always answering control. A logistic regression on all 1671 columns of the training half scores 0.778 in cross-validation while fitting its training folds perfectly. With the L1 penalty and C tuned to 0.06, cross-validated accuracy reaches 0.798; refitted on every patient the model keeps 40 columns, butyrate producers (*Roseburia*, *Butyrivibrio*) towards health and *Actinobacteria* towards IBD. A tree, a linear SVM and a small network all stay below it (0.763 to 0.793).

Every random draw takes the seed 2024 that all the Machine Learning labs share (`solution/seed.py`), not the subject's 42, so the split differs from the one the staff's code would draw.

## Layout

- `solution/` holds the hand-in `Lab4-regularization.ipynb` (the staff's notebook, every blank filled, every question answered under its code, executed), the two data files it reads, and `seed.py`.
- `solution-explained/` holds the Quarto book: six chapters following the questions, plus `recap.json`.

## What the handout provides

The subject notebook, and the staff's files unpacked in `handout/`: the subject again, the abundance table `gut_abundances.tsv` and the status list `ibd_status.lst`, both linked unchanged into `solution/`. No solution was distributed.

## Running it

```bash
conda activate m1ai        # built by ../../../../environment/install-environments.sh
cd solution && jupyter nbconvert --to notebook --execute --inplace Lab4-regularization.ipynb && cd ..
cd solution-explained && quarto render                                                 # the book, in _book/
```

The book shows the notebook's cells with the outputs they stored, so run the notebook before rendering when it changes.

## Where the explanation lives

This folder holds code. The lab note is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 4 - Regularization/Lab 4 - Regularization.md`,
and the concepts under `S7/Introduction to AI/Regularization/`.

## Source material

The lab notebook and the dataset it loads are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). The subject
sits in `handout/` and the data in `handout/` and `solution/`; `.publishignore`
keeps both out of this copy.
