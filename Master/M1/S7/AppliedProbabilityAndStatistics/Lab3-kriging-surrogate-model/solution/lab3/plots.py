"""The figures of the lab, one function each; every function draws on a new figure and returns it."""
import numpy as np
import matplotlib.pyplot as plt


def plot_correlations(correlations):
    """Draw the Series `correlations` (input name -> correlation) as horizontal bars, largest absolute value on top."""
    fig, ax = plt.subplots(figsize=(7, 3.4), layout="constrained")
    ordered = correlations.iloc[::-1]
    ax.barh(ordered.index, ordered.to_numpy())
    ax.axvline(0, color="grey", linewidth=0.8)
    ax.set(xlabel="correlation with the output", xlim=(-1, 1))
    return fig


def plot_output_against_inputs(frame, inputs, target):
    """Scatter `target` against each column of `inputs` of `frame`, one panel per input."""
    fig, axes = plt.subplots(1, len(inputs), figsize=(4.2 * len(inputs), 3.4), layout="constrained", sharey=True)
    for ax, column in zip(np.atleast_1d(axes), inputs):
        ax.scatter(frame[column], frame[target], s=6, alpha=0.4)
        ax.set_xlabel(column)
    np.atleast_1d(axes)[0].set_ylabel(target)
    return fig


def plot_conditioning(ranges, condition_numbers):
    """Plot each series of the dict `condition_numbers` ({label: values over `ranges`}) against the range, log-log."""
    fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
    for label, values in condition_numbers.items():
        ax.plot(ranges, values, marker="o", label=label)
    ax.set(xscale="log", yscale="log", xlabel="range lambda (standardised units)", ylabel="condition number")
    if len(condition_numbers) > 1:
        ax.legend()
    return fig


def plot_likelihood_surface(scores, ranges, nugget_ratios, minimiser, levels=12):
    """Draw the minus log-likelihood `scores` over (ratio, range), both on log axes, with `minimiser` (range, ratio) starred.

    Colours show the gap to the minimum, capped at `levels` units, so the flat
    region where the likelihood barely changes stands out.
    """
    fig, ax = plt.subplots(figsize=(6, 4.4), layout="constrained")
    gap = np.minimum(scores - scores.min(), levels)
    mesh = ax.pcolormesh(nugget_ratios, ranges, gap, shading="auto", cmap="viridis_r")
    ax.contour(nugget_ratios, ranges, scores - scores.min(), levels=[0.5, 2, 5], colors="white", linewidths=0.7)
    fig.colorbar(mesh, label="minus log-likelihood above its minimum")
    ax.scatter([minimiser[1]], [minimiser[0]], marker="*", s=180, color="red", label="maximum likelihood")
    ax.set(xscale="log", yscale="log", xlabel="nugget ratio p", ylabel="range lambda (standardised units)")
    ax.legend(loc="upper right")
    return fig


def plot_predicted_against_true(predicted, observed, unit_label):
    """Scatter `predicted` against `observed` with the line y = x; `unit_label` names the output on both axes."""
    fig, ax = plt.subplots(figsize=(4.6, 4.4), layout="constrained")
    ax.scatter(observed, predicted, s=6, alpha=0.4)
    limits = [min(np.min(observed), np.min(predicted)), max(np.max(observed), np.max(predicted))]
    ax.plot(limits, limits, color="grey", linestyle="--", linewidth=1, label="perfect prediction")
    ax.set(xlabel=f"simulated {unit_label}", ylabel=f"kriging prediction of {unit_label}", aspect="equal")
    ax.legend(loc="upper left")
    return fig


def draw_surface(ax, axis_values, surface, design, levels=None):
    """Fill `ax` with the contour map of `surface` over the grid `axis_values` (x values, y values) and mark the `design` points (n, 2).

    Returns the contour set, for a shared colour bar.
    """
    filled = ax.contourf(*axis_values, surface, levels=levels if levels is not None else 20, cmap="viridis")
    ax.scatter(design[:, 0], design[:, 1], s=8, facecolor="white", edgecolor="black", linewidth=0.4)
    return filled


def plot_response_surface(axis_values, surface, design, labels, output_label, candidate=None):
    """Draw one response surface with its design points, a colour bar named `output_label`, and an optional `candidate` point (1, 2).

    `labels` are the two axis names.
    """
    fig, ax = plt.subplots(figsize=(6.4, 4.8), layout="constrained")
    filled = draw_surface(ax, axis_values, surface, design)
    if candidate is not None:
        ax.scatter(candidate[:, 0], candidate[:, 1], marker="X", s=140, color="red", edgecolor="white", label="candidate design")
        ax.legend(loc="upper left")
    fig.colorbar(filled, label=output_label)
    ax.set(xlabel=labels[0], ylabel=labels[1])
    return fig


def plot_surfaces_side_by_side(axis_values, surfaces, design, labels, output_label):
    """Draw the dict `surfaces` ({title: surface}) as small multiples sharing one colour scale and one colour bar."""
    fig, axes = plt.subplots(1, len(surfaces), figsize=(4.3 * len(surfaces), 4), layout="constrained", sharey=True)
    stacked = np.stack(list(surfaces.values()))
    levels = np.linspace(stacked.min(), stacked.max(), 21)
    for ax, (title, surface) in zip(axes, surfaces.items()):
        filled = draw_surface(ax, axis_values, surface, design, levels)
        ax.set_title(title, fontsize=9)
        ax.set_xlabel(labels[0])
    axes[0].set_ylabel(labels[1])
    fig.colorbar(filled, ax=axes, label=output_label)
    return fig


def plot_learning_curves(errors_by_rule):
    """Plot test RMSE against runs added, the median and 10-90 % band of each matrix of the dict `errors_by_rule` ({rule: (repeats, steps) array})."""
    fig, ax = plt.subplots(figsize=(7, 3.8), layout="constrained")
    for (rule, errors), marker in zip(errors_by_rule.items(), "os^"):
        steps = np.arange(errors.shape[1])
        low, median, high = np.quantile(errors, [0.1, 0.5, 0.9], axis=0)
        line, = ax.plot(steps, median, marker=marker, label=f"{rule}, median of {len(errors)}")
        ax.fill_between(steps, low, high, color=line.get_color(), alpha=0.15, linewidth=0)
    ax.set(xlabel="runs added to the initial design", ylabel="test RMSE")
    ax.legend(loc="upper right", title="bands: 10 to 90 % of repetitions", title_fontsize=8)
    return fig
