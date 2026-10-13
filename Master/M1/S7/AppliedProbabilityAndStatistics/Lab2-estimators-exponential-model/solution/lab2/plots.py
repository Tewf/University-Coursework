"""The figures of the lab, one function each; every function draws on a new figure and returns it."""
import numpy as np
import matplotlib.pyplot as plt

from .confidence_intervals import quantile_gap


def plot_running_means(paths, target, ylim=None):
    """Plot each running-mean path of the dict `paths` ({name: array}) against k, with a dashed line at `target`.

    With several series (at most four) each is named in the legend and, nudged
    apart so the names do not overlap, at its right end. `ylim` is an optional
    (low, high) pair.
    """
    fig, ax = plt.subplots(figsize=(7, 3.6), layout="constrained")
    for name, path in paths.items():
        ax.plot(np.arange(1, path.size + 1), path, label=name)
    ax.axhline(target, color="grey", linestyle="--", linewidth=1)
    ax.set(xlabel="number of values k", ylabel="mean of the first k values")
    if ylim is not None:
        ax.set_ylim(ylim)
    if len(paths) > 1:
        ax.legend(loc="upper right")
        _label_line_ends(ax, paths)
    return fig


def _label_line_ends(ax, paths):
    """Write each path's name just right of its last point, pushing neighbouring names a minimum distance apart."""
    low, high = ax.get_ylim()
    gap = 0.055 * (high - low)
    ends = sorted(((path[-1], name) for name, path in paths.items()))
    positions = [end for end, _ in ends]
    for i in range(1, len(positions)):
        positions[i] = max(positions[i], positions[i - 1] + gap)
    colors = {line.get_label(): line.get_color() for line in ax.get_lines()}
    size = max(path.size for path in paths.values())
    ax.set_xlim(right=size * 1.18)
    for (_, name), position in zip(ends, positions):
        ax.text(size * 1.02, position, name, color=colors[name], va="center", fontsize=8)


def plot_normal_check(means, approximation, bins):
    """Draw, side by side, the histogram of `means` with the normal density `approximation`, their two distribution functions, and a normal QQ-plot.

    `approximation` is a frozen normal law; `bins` is passed to the histogram.
    """
    fig, axes = plt.subplots(1, 3, figsize=(11, 3.4), layout="constrained")
    grid = np.linspace(means.min(), means.max(), 400)
    ordered = np.sort(means)
    levels = np.arange(1, ordered.size + 1) / ordered.size

    axes[0].hist(means, bins=bins, density=True, alpha=0.6, label="simulated means")
    axes[0].plot(grid, approximation.pdf(grid), label="normal density")
    axes[0].set(xlabel="sample mean", ylabel="density", title="Histogram")
    axes[0].legend(loc="upper left")

    axes[1].step(ordered, levels, where="post", label="empirical")
    axes[1].plot(grid, approximation.cdf(grid), label="normal")
    axes[1].set(xlabel="sample mean", ylabel="probability", title="Distribution function")
    axes[1].legend(loc="lower right")

    theoretical = approximation.ppf((np.arange(ordered.size) + 0.5) / ordered.size)
    axes[2].plot(theoretical, ordered, ".", markersize=2)
    axes[2].plot(grid, grid, color="grey", linewidth=1)
    axes[2].set(xlabel="normal quantile", ylabel="sample quantile", title="QQ-plot")
    return fig


def plot_estimator_laws(estimates, limit_laws, bins=40):
    """Plot, one panel per column of `estimates`, its histogram and the density of the matching frozen law in `limit_laws`.

    The axis stops at the 0.1 % and 99.9 % quantiles so that a few extreme draws do not flatten the picture.
    """
    fig, axes = plt.subplots(1, len(estimates.columns), figsize=(9, 3.4), sharex=True, layout="constrained")
    low, high = np.quantile(estimates.to_numpy(), [0.001, 0.999])
    grid = np.linspace(low, high, 400)
    for ax, name in zip(axes, estimates.columns):
        ax.hist(estimates[name], bins=bins, range=(low, high), density=True, alpha=0.6, label="simulated")
        ax.plot(grid, limit_laws[name].pdf(grid), label="limit law")
        ax.set(xlabel=f"{name} estimator", title=f"{name} estimator")
        ax.legend()
    axes[0].set_ylabel("density")
    return fig


def plot_coverage_by_size(coverage_by_method, level):
    """Plot coverage against sample size for each Series of the dict `coverage_by_method`, with the nominal `level` dashed."""
    fig, ax = plt.subplots(figsize=(6.5, 3.6), layout="constrained")
    for name, coverage in coverage_by_method.items():
        ax.plot(coverage.index, coverage.values, marker="o", label=name)
    ax.axhline(level, color="grey", linestyle="--", linewidth=1, label="nominal level")
    ax.set(xscale="log", xlabel="sample size n", ylabel="share of intervals containing the rate",
           ylim=(level - 0.05, level + 0.05))
    ax.legend()
    return fig


def plot_width_by_split(sample_sizes, alpha, best_splits):
    """Plot the width of the exact interval, relative to the symmetric split, against the split, for each size.

    `best_splits` maps each size to its narrowest split, marked by a dot.
    """
    fig, ax = plt.subplots(figsize=(6.5, 3.6), layout="constrained")
    splits = np.linspace(0.02, 0.98, 200)
    for size in sample_sizes:
        relative = quantile_gap(splits, size, alpha) / quantile_gap(0.5, size, alpha)
        line, = ax.plot(splits, relative, label=f"n = {size}")
        best = best_splits[size]
        ax.plot(best, quantile_gap(best, size, alpha) / quantile_gap(0.5, size, alpha), "o", color=line.get_color())
    ax.set(xlabel="share of the risk that theta lies below the interval", ylabel="width / width of the symmetric split",
           ylim=(0.97, 1.12))
    ax.legend()
    return fig
