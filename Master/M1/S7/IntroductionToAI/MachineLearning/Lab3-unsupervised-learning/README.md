# Lab3: Unsupervised learning on digit images

k-means clustering on handwritten digits, then PCA and t-SNE, and why
clustering noisy high-dimensional data needs dimensionality reduction first.

## State

All eight questions are answered in `Lab3-unsupervised-learning-solved.ipynb` at
the root, committed with its output: 18 figures, one clean run top to bottom.
Each question of the subject is followed by a markdown cell holding the answer,
including the high-dimension proof, which is written out rather than sketched and
checked by a simulation cell beside it. Reviewed on 3 October: the Calinski-Harabasz
reading, the perplexity band and the sample count were corrected against the run, and
an answer was added under the first question. Re-seeded on 4 October with the
`SEED` shared by every Machine Learning lab (`../seed.py`), rerun twice with identical
output, and every answer rechecked against the new numbers. Ran end to end in 27 s.

Three results worth the detour:

- **The three cluster-quality criteria disagree, and that is the answer.** Over
  k = 2…20, AMI peaks at 11, the silhouette at 9, and Calinski-Harabasz at 3, then
  falling almost steadily to k = 20. No single number picks k; what
  picks it is knowing which criterion answers which question.
- **k-means fails on the digits in a specific, legible way.** Purity 0.794 at
  k = 10: digits 0, 6 and 7 come back 97–99 % intact, while **3 and 9 share one
  cluster** and the 1s are split across three. At 8×8 a 3 and a 9 differ by about one
  stroke, so the clustering has found a real property of the data.
- **PCA before k-means on noisy data has an interior optimum.** AMI goes 0.1454
  with no reduction, 0.1949 at 4 components, back to 0.1666 at 10. That shape is
  question 6's proof made visible: too few components cut into the class
  separation, too many let the noise back in.

## What the handout provides

`handout/` holds the subject notebook and the staff's own worked solution. The
digit images are scikit-learn's bundled dataset, so nothing else is provided.

Despite the subject's opening line, the data is **not** MNIST: it is sklearn's
`load_digits`, 1797 images at 8×8, where MNIST is 70 000 at 28×28. The
difference shows up directly in the answers.

## Running it

One conda environment serves every lab, declared in `../../environment.yml`:

```bash
conda env create -f ../../environment.yml
conda activate m1ai-intro-ai
```

The answered notebook is at the root, under the `-solved` suffix that tells it
apart from the subject it was filled from:

```bash
jupyter lab Lab3-unsupervised-learning-solved.ipynb
```

To start over from the blank subject, copy it out under that same suffix — the
copy is what gets committed, `handout/` never changes:

```bash
cp handout/Lab3-unsupervised-learning.ipynb Lab3-unsupervised-learning-solved.ipynb
```

Note that the subject's last cell no longer runs as distributed: it calls
`inverse_transform` on a single 1-D centroid, which current scikit-learn rejects.

## Where the explanation lives

This folder holds code. The concept note for it is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 3 - Unsupervised Learning.md`.

## Source material

The lab notebook and its official solution are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). Both sit in
`handout/`, and `.publishignore` keeps that directory out of this copy.
