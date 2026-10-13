"""Draws from the usual laws, each paired with its scipy law, and the figures that compare them (Exercise 2).

Every `simulate_*` function takes the generator `rng` and a `size` (an int or a
shape tuple) and returns `(sample, law)`: the draws and the frozen
`scipy.stats` distribution they follow, so the theory is never retyped.
"""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


def simulate_uniform(rng, size, low=0.0, high=1.0):
    """Draw `size` values of U(low, high); return `(sample, frozen uniform law)`."""
    return rng.uniform(low, high, size), stats.uniform(loc=low, scale=high - low)


def simulate_binomial(rng, size, trials, probability):
    """Draw `size` values of B(trials, probability); return `(sample, frozen binomial law)`."""
    return rng.binomial(trials, probability, size), stats.binom(trials, probability)


def simulate_normal(rng, size, mean=0.0, std=1.0):
    """Draw `size` values of N(mean, std**2), `std` being a standard deviation; return `(sample, frozen normal law)`."""
    return rng.normal(mean, std, size), stats.norm(loc=mean, scale=std)


def simulate_exponential(rng, size, rate):
    """Draw `size` values of the exponential law of the given rate; return `(sample, frozen law)`.

    Both numpy and scipy are parametrised by the scale 1 / rate, not by the rate.
    """
    return rng.exponential(scale=1 / rate, size=size), stats.expon(scale=1 / rate)


def moment_comparison(sample, law):
    """Return a Series: empirical and theoretical mean and variance of `sample` against `law`.

    The empirical variance divides by n - 1; the theory comes from `law.mean()` and `law.var()`.
    """
    return pd.Series({
        "empirical mean": np.mean(sample), "theoretical mean": law.mean(),
        "empirical variance": np.var(sample, ddof=1), "theoretical variance": law.var(),
    })


def plot_against_law(axes, sample, law, title="", bins="auto"):
    """Draw `sample` as a density histogram on `axes` with the law of `law` on top.

    A discrete law (one with a `pmf`) is drawn as relative frequencies per integer
    against its pmf; a continuous law as a histogram against its density.
    The title and a legend are added; returns `axes`.
    """
    if hasattr(law, "pmf"):
        values, counts = np.unique(sample, return_counts=True)
        axes.bar(values, counts / len(sample), width=0.8, alpha=0.7, label="simulated")
        support = np.arange(values.min(), values.max() + 1)
        axes.plot(support, law.pmf(support), "o", color="C1", label="theory (pmf)")
        axes.set_ylabel("probability")
    else:
        axes.hist(sample, bins=bins, density=True, alpha=0.7, label="simulated")
        grid = np.linspace(min(sample.min(), law.ppf(0.001)), max(sample.max(), law.ppf(0.999)), 300)
        axes.plot(grid, law.pdf(grid), color="C1", label="theory (density)")
        axes.set_ylabel("density")
    axes.set_title(title)
    axes.set_ylim(top=1.3 * axes.get_ylim()[1])
    axes.legend(loc="upper right")
    return axes
