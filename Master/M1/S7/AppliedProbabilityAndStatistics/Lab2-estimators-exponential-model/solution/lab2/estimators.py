"""Two estimators of the rate of an exponential law: bias, variance, risk and limit laws."""
import numpy as np
import pandas as pd
from scipy import stats


def rate_estimators(samples):
    """Return both rate estimators of every row of `samples`, a (N, n) matrix of exponential draws.

    The result is a DataFrame of N rows with columns "first" = n / sum(x), the
    inverse sample mean, and "second" = sqrt(2 n / sum(x^2)).
    """
    n = samples.shape[1]
    return pd.DataFrame({
        "first": n / samples.sum(axis=1),
        "second": np.sqrt(2 * n / (samples ** 2).sum(axis=1)),
    })


def empirical_risk(estimates, theta):
    """Return bias, variance and quadratic risk of each column of `estimates`, for the true value `theta`.

    The variance divides by the number of replications (not by that number
    minus one), so that risk = variance + bias ** 2 holds exactly.
    """
    bias = estimates.mean() - theta
    variance = estimates.var(ddof=0)
    risk = ((estimates - theta) ** 2).mean()
    return pd.DataFrame({"bias": bias, "variance": variance, "risk": risk})


def exact_first_estimator_risk(sample_size, theta):
    """Return the exact bias, variance and quadratic risk of the first estimator (needs sample_size > 2).

    Follows from the sum of the sample being Gamma(sample_size, rate theta).
    """
    n = sample_size
    return pd.Series({
        "bias": theta / (n - 1),
        "variance": n ** 2 * theta ** 2 / ((n - 1) ** 2 * (n - 2)),
        "risk": (n + 2) * theta ** 2 / ((n - 1) * (n - 2)),
    })


def asymptotic_variance_factors():
    """Return {estimator: c} such that sqrt(n) * (estimate - theta) tends to N(0, c * theta ** 2).

    By the delta method: c = 1 for the first estimator, 5 / 4 for the second.
    """
    return {"first": 1.0, "second": 5.0 / 4.0}


def limit_laws(theta, sample_size):
    """Return {estimator: frozen normal law} approximating each estimator at `sample_size`.

    The law is N(theta, c * theta ** 2 / sample_size) with c from `asymptotic_variance_factors`.
    """
    return {
        name: stats.norm(loc=theta, scale=np.sqrt(factor) * theta / np.sqrt(sample_size))
        for name, factor in asymptotic_variance_factors().items()
    }


def limit_law_distances(estimates, theta, sample_size):
    """Return the Kolmogorov distance of each column of `estimates` to its limit law at `sample_size`, as a Series."""
    laws = limit_laws(theta, sample_size)
    return pd.Series({name: stats.kstest(estimates[name], laws[name].cdf).statistic for name in estimates})


def simulate_estimates(theta, sample_size, replications, rng):
    """Draw `replications` exponential samples of rate `theta` and return `rate_estimators` of each (a DataFrame)."""
    samples = rng.exponential(scale=1 / theta, size=(replications, sample_size))
    return rate_estimators(samples)
