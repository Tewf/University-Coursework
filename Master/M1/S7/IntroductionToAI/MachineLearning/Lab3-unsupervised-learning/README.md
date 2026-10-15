# Lab3: Clustering and reducing handwritten digits

k-means groups scikit-learn's 1797 handwritten digits (8 × 8 pixels, 64 dimensions) without their labels, and is judged with indices that use the labels and indices that do not. PCA and t-SNE draw the digits in two dimensions. A short computation shows why, with noise on every pixel, all distances become alike in high dimension, and noisy digits are then clustered directly and after a PCA projection.

## State

Done: the eight questions of the subject, the proof included, in the staff's notebook completed as the hand-in and executed, and an explained Quarto book of three chapters. Over k = 2 to 20 the indices disagree: AMI peaks at k = 11 (0.773), the silhouette at 9, Calinski-Harabasz at 3. At k = 10 the purity is 0.794, with 3 and 9 sharing a cluster. 21 of the 64 components keep 90 % of the variance; t-SNE separates the ten digits from perplexity 10. With noise of standard deviation 13, k-means falls from AMI 0.7670 to 0.1454; PCA first raises it to 0.1949 at 4 components, an interior optimum that the computation of $\mathbb E\|X_i - \mu_j\|^2 = \Delta^2 + n\sigma^2$ explains.

The subject's last cell fails on the installed scikit-learn (`inverse_transform` on a 1-D centroid); the hand-in passes the block of centroids at once. The subject's opening calls the data MNIST; it is scikit-learn's `load_digits`. Every random draw takes the seed shared by the Machine Learning labs.

## Layout

- `solution/` holds the hand-in `Lab3-unsupervised-learning.ipynb` (the staff's notebook, every blank filled and every question answered, executed) and `seed.py`, a link to the Machine Learning labs' shared seed, so the notebook runs from this folder alone.
- `solution-explained/` holds the Quarto book: three chapters following the subject (its figures are drawn from the hand-in's tagged cells, re-run with `run_cells` from the shared explained tools) and `recap.json`.

## What the handout provides

The subject as a notebook, `handout/Lab3-unsupervised-learning.ipynb`, and the staff's correction beside it, `handout/Lab3-unsupervised-learning-solution.ipynb`. The images are scikit-learn's bundled digits dataset, so nothing else is provided.

## Running it

Every lab runs in `m1ai`, the M1 environment that
[install-environments.sh](../../../../environment/install-environments.sh) builds once per machine:

```bash
conda activate m1ai
cd solution && jupyter nbconvert --to notebook --execute --inplace Lab3-unsupervised-learning.ipynb && cd ..   # the hand-in, executed (about 20 s)
cd solution-explained && quarto render                                                                       # the book, in _book/
```

## Where the explanation lives

This folder holds code. The note for this lab is in the Notes vault, under
`S7/Introduction to AI/Labs - Machine Learning/Lab 3 - Unsupervised Learning.md`,
and the concepts it uses under `S7/Introduction to AI/Unsupervised Learning/`.

## Source material

The lab notebook and its official solution are by Nguyen Kim Thang (UGA) and
are not redistributed here: see [NOTICE](../../../../../../NOTICE). Both sit in
`handout/`, and `.publishignore` keeps that directory out of this copy.
