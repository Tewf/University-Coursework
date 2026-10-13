"""Summaries and plots of one numerical sample (Exercise 1)."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats


def summary(sample):
    """Return the usual descriptive statistics of `sample` as a pandas Series.

    Takes a 1-D array-like of numbers. The Series is indexed by the statistic's
    name (mean, median, variance, std, min, q1, q3, max, skewness); variance and
    standard deviation divide by n - 1, the skewness is the biased moment ratio
    of `scipy.stats.skew`.
    """
    x = np.asarray(sample, dtype=float)
    return pd.Series({
        "mean": x.mean(),
        "median": np.median(x),
        "variance": x.var(ddof=1),
        "std": x.std(ddof=1),
        "min": x.min(),
        "q1": np.quantile(x, 0.25),
        "q3": np.quantile(x, 0.75),
        "max": x.max(),
        "skewness": stats.skew(x),
    })


def plot_boxplot_and_histogram(sample, unit="", bins="auto"):
    """Draw a horizontal boxplot above a histogram of `sample`, on one shared axis.

    `unit` labels the horizontal axis (e.g. "months"); `bins` is passed to
    `Axes.hist`. Returns the matplotlib Figure; the caller shows or saves it.
    """
    figure, (box_axes, hist_axes) = plt.subplots(
        2, 1, sharex=True, figsize=(6, 3.6), height_ratios=[1, 3], layout="constrained")
    box_axes.boxplot(sample, orientation="horizontal", widths=0.6)
    box_axes.set_yticks([])
    hist_axes.hist(sample, bins=bins)
    hist_axes.set_xlabel(f"value ({unit})" if unit else "value")
    hist_axes.set_ylabel("count")
    return figure
