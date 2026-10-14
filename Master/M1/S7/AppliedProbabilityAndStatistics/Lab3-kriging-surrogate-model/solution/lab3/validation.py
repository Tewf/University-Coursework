"""Scores of a surrogate against held-out simulator outputs."""
import numpy as np


def root_mean_squared_error(predicted, observed):
    """Return sqrt(mean((predicted - observed)^2)), in the unit of the output."""
    return float(np.sqrt(np.mean((np.asarray(predicted) - np.asarray(observed)) ** 2)))


def r_squared(predicted, observed):
    """Return 1 - SSE / SST: the share of the variance of `observed` the predictions explain (1 is perfect, 0 is the mean)."""
    observed = np.asarray(observed)
    residual = np.sum((np.asarray(predicted) - observed) ** 2)
    return float(1 - residual / np.sum((observed - observed.mean()) ** 2))
