"""Confidence intervals for the rate of an exponential law: exact (chi-square) and asymptotic."""
import numpy as np
import pandas as pd
from scipy import optimize, stats


def exact_interval(samples, alpha, split):
    """Return the chi-square interval of level 1 - alpha for every row of `samples`, a (N, n) matrix.

    `split` in (0, 1) is the share of `alpha` given to the event "theta lies below the interval".
    The result is a (N, 2) array of lower and upper ends; the level is exact
    for every n.
    """
    n = samples.shape[1]
    scale = 2 * samples.sum(axis=1)
    lower = stats.chi2.ppf(split * alpha, df=2 * n) / scale
    upper = stats.chi2.ppf(1 - (1 - split) * alpha, df=2 * n) / scale
    return np.column_stack([lower, upper])


def asymptotic_interval(samples, alpha):
    """Return the plug-in normal interval of asymptotic level 1 - alpha for every row of `samples`.

    Centred on the inverse sample mean, with half-width u * estimate / sqrt(n)
    where u is the normal quantile of order 1 - alpha / 2; a (N, 2) array.
    """
    n = samples.shape[1]
    estimate = 1 / samples.mean(axis=1)
    half_width = stats.norm.ppf(1 - alpha / 2) * estimate / np.sqrt(n)
    return np.column_stack([estimate - half_width, estimate + half_width])


def coverage_report(intervals, theta):
    """Return the share of `intervals` ((N, 2) array) containing `theta`, and the shares lying wholly above and below it."""
    lower, upper = intervals[:, 0], intervals[:, 1]
    return pd.Series({
        "coverage": np.mean((lower <= theta) & (theta <= upper)),
        "entirely above theta": np.mean(lower > theta),
        "entirely below theta": np.mean(upper < theta),
        "mean width": np.mean(upper - lower),
    })


def coverage_by_size(interval_function, theta, sample_sizes, replications, rng):
    """Return the coverage of `interval_function(samples)` for each sample size, as a Series indexed by size.

    `interval_function` maps a (N, n) matrix to a (N, 2) array, e.g.
    `lambda s: exact_interval(s, 0.1, 0.5)`. Samples are exponential of rate `theta`.
    """
    coverage = {}
    for size in sample_sizes:
        samples = rng.exponential(scale=1 / theta, size=(replications, size))
        coverage[size] = coverage_report(interval_function(samples), theta)["coverage"]
    return pd.Series(coverage)


def quantile_gap(split, sample_size, alpha):
    """Return the distance between the two chi-square quantiles of the exact interval.

    The width of the interval is this gap divided by 2 n times the sample
    mean, so for a given n the gap decides which split is narrowest.
    """
    degrees = 2 * sample_size
    return stats.chi2.ppf(1 - (1 - split) * alpha, df=degrees) - stats.chi2.ppf(split * alpha, df=degrees)


def narrowest_split(sample_size, alpha):
    """Return the split in (0, 1) minimising the width of the exact interval for `sample_size` and `alpha`."""
    result = optimize.minimize_scalar(
        quantile_gap, bounds=(1e-6, 1 - 1e-6), args=(sample_size, alpha), method="bounded",
        options={"xatol": 1e-8},
    )
    return result.x
