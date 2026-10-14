"""Ordinary kriging with the exponential-plus-nugget covariance: fit on a design, predict a mean and a variance.

Ordinary kriging: the constant mean is unknown and estimated by generalised
least squares, which is the beta of the concentrated likelihood; the prediction
variance carries the extra term this estimation costs. Linear algebra goes
through one Cholesky factor, never an explicit inverse (Rasmussen and Williams,
Gaussian Processes for Machine Learning, 2006, algorithm 2.1).
"""
from dataclasses import dataclass

import numpy as np
from scipy.linalg import cho_factor, cho_solve

from .covariance import cross_correlation, design_correlation


@dataclass(frozen=True)
class KrigingModel:
    """A kriging predictor fitted on `design` (n, d) with outputs `values` (n,).

    Build it with `fit`. `total_variance` is s2 = sigma^2 + tau^2; `mean` is
    the GLS estimate of the constant mean; `weights` is R^-1 (y - mean).
    """
    design: np.ndarray
    values: np.ndarray
    range_: float
    nugget_ratio: float
    total_variance: float
    mean: float
    weights: np.ndarray
    factor: tuple

    @classmethod
    def fit(cls, design, values, range_, nugget_ratio, total_variance=None):
        """Return the model of `values` observed at `design` for the given range and nugget ratio.

        `total_variance=None` estimates it in closed form, as the maximiser of
        the likelihood once range and ratio are fixed: s2 = r' R^-1 r / n.
        Passing a number fixes it instead (a known noise level, case A).
        """
        design, values = np.asarray(design, dtype=float), np.asarray(values, dtype=float)
        factor = cho_factor(design_correlation(design, range_, nugget_ratio), lower=True)
        ones = np.ones(len(values))
        mean = ones @ cho_solve(factor, values) / (ones @ cho_solve(factor, ones))
        weights = cho_solve(factor, values - mean)
        if total_variance is None:
            total_variance = (values - mean) @ weights / len(values)
        return cls(design, values, range_, nugget_ratio, total_variance, mean, weights, factor)

    def predict(self, points, with_variance=False):
        """Return the kriging mean at `points` (m, d), and with `with_variance` the pair (mean, variance).

        The variance is that of the noise-free process, s2 [(1 - p) - k' R^-1 k
        + (1 - 1' R^-1 k)^2 / 1' R^-1 1], clipped at 0 against rounding.
        """
        correlations = cross_correlation(np.asarray(points, dtype=float), self.design, self.range_, self.nugget_ratio)
        mean = self.mean + correlations @ self.weights
        if not with_variance:
            return mean
        solved = cho_solve(self.factor, correlations.T)
        ones = np.ones(len(self.values))
        mean_term = (1 - ones @ solved) ** 2 / (ones @ cho_solve(self.factor, ones))
        variance = self.total_variance * ((1 - self.nugget_ratio) - np.sum(correlations.T * solved, axis=0) + mean_term)
        return mean, np.clip(variance, 0, None)
