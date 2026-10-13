"""Exercise 1: independent draws from a finite distribution, their table and their charts."""
import numpy as np
import pandas as pd


def draw_from_discrete(rng, probabilities, size, outcomes=None):
    """Return `size` independent draws, each equal to outcome k with probability `probabilities[k]`.

    `rng` is a numpy Generator. `outcomes` defaults to 1..len(probabilities); the
    probabilities must be non-negative and sum to 1. Draws are with replacement.
    """
    probabilities = np.asarray(probabilities, dtype=float)
    if outcomes is None:
        outcomes = np.arange(1, len(probabilities) + 1)
    return rng.choice(outcomes, size=size, replace=True, p=probabilities)


def frequency_table(sample, outcomes=None):
    """Return a Series of counts indexed by outcome, sorted by outcome.

    Outcomes listed in `outcomes` but absent from `sample` appear with a count of 0.
    """
    counts = pd.Series(sample).value_counts().sort_index()
    return counts if outcomes is None else counts.reindex(outcomes, fill_value=0)


def plot_pie_and_bars(counts, axes, colors=None):
    """Draw `counts` (a Series) as a pie chart on `axes[0]` and as bars on `axes[1]`."""
    axes[0].pie(counts, labels=counts.index, colors=colors)
    axes[0].set_title("Share of the draws")
    axes[1].bar(counts.index.astype(str), counts.to_numpy(), color=colors)
    axes[1].set_xlabel("outcome")
    axes[1].set_ylabel("number of draws")
    axes[1].set_title("Count of the draws")
