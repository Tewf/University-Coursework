"""Choosing the range and the nugget ratio by maximum likelihood over a grid.

Two versions of the Gaussian minus log-likelihood of the design outputs:
the handout's, where the mean is the sample mean and the total variance is
fixed at the sample variance, and the concentrated one of Roustant et al.
(2012, sec. 2.3), where both are replaced by their closed-form maximisers
given (range, ratio) and only those two remain to be searched.
"""
import numpy as np
from scipy.linalg import cho_factor, cho_solve

from .covariance import design_correlation


def _log_determinant(factor):
    """Return log |R| from the Cholesky factor of R."""
    return 2 * np.sum(np.log(np.diag(factor[0])))


def fixed_variance_nll(design, values, range_, nugget_ratio):
    """Return the minus log-likelihood of `values` at `design` with mean = sample mean and s2 = sample variance (n - 1).

    The handout's version: s2 is not re-estimated for each (range, ratio).
    """
    n = len(values)
    total_variance = np.var(values, ddof=1)
    factor = cho_factor(total_variance * design_correlation(design, range_, nugget_ratio), lower=True)
    residuals = values - values.mean()
    return 0.5 * (n * np.log(2 * np.pi) + _log_determinant(factor) + residuals @ cho_solve(factor, residuals))


def concentrated_nll(design, values, range_, nugget_ratio):
    """Return the concentrated minus log-likelihood of `values` at `design` for one (range, ratio).

    With beta the GLS mean and s2 = r' R^-1 r / n plugged in, it equals
    n/2 log(2 pi s2) + 1/2 log |R| + n/2.
    """
    n = len(values)
    factor = cho_factor(design_correlation(design, range_, nugget_ratio), lower=True)
    ones = np.ones(n)
    mean = ones @ cho_solve(factor, values) / (ones @ cho_solve(factor, ones))
    residuals = values - mean
    total_variance = residuals @ cho_solve(factor, residuals) / n
    return 0.5 * (n * np.log(2 * np.pi * total_variance) + _log_determinant(factor) + n)


def likelihood_grid(nll, design, values, ranges, nugget_ratios):
    """Return the (len(ranges), len(nugget_ratios)) array of `nll(design, values, range, ratio)` over the grid."""
    return np.array([[nll(design, values, range_, ratio) for ratio in nugget_ratios] for range_ in ranges])


def grid_minimiser(scores, ranges, nugget_ratios):
    """Return (range, ratio, score, on_edge) at the smallest entry of `scores`.

    `on_edge` is True when the minimum sits on the border of the grid, where
    the true minimiser may lie outside it and the grid should be widened.
    """
    i, j = np.unravel_index(np.argmin(scores), scores.shape)
    on_edge = i in (0, len(ranges) - 1) or j in (0, len(nugget_ratios) - 1)
    return ranges[i], nugget_ratios[j], scores[i, j], on_edge
