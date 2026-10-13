"""Law of large numbers and central limit theorem by simulation (Exercises 3 and 4).

A `simulate` argument is any callable `simulate(rng, size) -> (sample, law)`, such as
a `lab1.simulation.simulate_*` function with its parameters fixed by `functools.partial`.
"""
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats


def running_means(draws):
    """Return the running mean along the last axis of `draws`: entry k holds the mean of the first k + 1 values."""
    draws = np.asarray(draws, dtype=float)
    return np.cumsum(draws, axis=-1) / np.arange(1, draws.shape[-1] + 1)


def sample_means(rng, simulate, number_of_samples, sample_size):
    """Return the means of `number_of_samples` independent samples of size `sample_size`.

    The draws form one (number_of_samples, sample_size) matrix; the result is a
    vector of `number_of_samples` means and the law the draws follow.
    """
    draws, law = simulate(rng, (number_of_samples, sample_size))
    return draws.mean(axis=1), law


def limiting_normal(law, sample_size):
    """Return the normal law that the mean of `sample_size` draws of `law` approaches: N(mean, variance / n)."""
    return stats.norm(loc=law.mean(), scale=law.std() / np.sqrt(sample_size))


def plot_running_means(rng, simulate, paths, length):
    """Draw `paths` independent running-mean curves of `length` draws, with the true mean as a horizontal line.

    Returns the matplotlib Figure.
    """
    draws, law = simulate(rng, (paths, length))
    figure, axes = plt.subplots(figsize=(7, 3.8), layout="constrained")
    steps = np.arange(1, length + 1)
    for path, curve in enumerate(running_means(draws), start=1):
        axes.plot(steps, curve, linewidth=1.2, label=f"path {path}")
    axes.axhline(law.mean(), color="black", linestyle="--", label="true mean")
    axes.set_xlabel("number of draws k")
    axes.set_ylabel("mean of the first k draws")
    axes.legend(ncols=2)
    return figure


def plot_sample_mean_grid(rng, simulators, sample_sizes, number_of_samples):
    """Draw a grid of histograms of sample means: one row per entry of `simulators`, one column per size.

    `simulators` maps a row label to a `simulate` callable. Each panel overlays the
    limiting normal density of `limiting_normal`. Returns the matplotlib Figure.
    """
    figure, grid = plt.subplots(len(simulators), len(sample_sizes), squeeze=False,
                                figsize=(3 * len(sample_sizes), 2.8 * len(simulators)), layout="constrained")
    for row, (label, simulate) in zip(grid, simulators.items()):
        for axes, size in zip(row, sample_sizes):
            means, law = sample_means(rng, simulate, number_of_samples, size)
            limit = limiting_normal(law, size)
            axes.hist(means, bins=40, density=True, alpha=0.7)
            points = np.linspace(means.min(), means.max(), 300)
            axes.plot(points, limit.pdf(points), color="C1")
            axes.set_title(f"{label}, n = {size}")
            axes.set_xlabel("sample mean")
    return figure


def plot_normal_qq(rng, simulators, sample_size, number_of_samples):
    """Draw one normal QQ-plot of sample means per entry of `simulators`, side by side.

    Takes the same `simulators` mapping as `plot_sample_mean_grid`. Returns the Figure.
    """
    figure, row = plt.subplots(1, len(simulators), squeeze=False, figsize=(3.4 * len(simulators), 3.2), layout="constrained")
    for axes, (label, simulate) in zip(row[0], simulators.items()):
        means, _ = sample_means(rng, simulate, number_of_samples, sample_size)
        stats.probplot(means, dist="norm", plot=axes)
        axes.set_title(f"{label}, n = {sample_size}")
    return figure
