"""Exercise 4: home goals of a football season, tallied and set against a Poisson count."""
import pandas as pd
from scipy.stats import poisson


def goal_counts(goals):
    """Return a Series of counts indexed by every integer from 0 to the largest value of `goals`.

    Values that never occur inside that range appear with a count of 0.
    """
    counts = pd.Series(goals).value_counts()
    return counts.reindex(range(int(counts.index.max()) + 1), fill_value=0)


def poisson_expected_counts(rate, total, values):
    """Return `total` times the Poisson(`rate`) probability of each integer in `values`."""
    return total * poisson.pmf(values, mu=rate)


def plot_counts(ax, counts, label, xlabel):
    """Draw `counts` (a Series indexed by value) as bars on `ax`, with a legend entry `label`."""
    ax.bar(counts.index, counts.to_numpy(), label=label)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("number of matches")
    ax.legend()


def plot_observed_against_poisson(ax, counts, rate, xlabel):
    """Draw `counts` and the Poisson(`rate`) counts of the same total side by side on `ax`."""
    values = counts.index.to_numpy()
    expected = poisson_expected_counts(rate, counts.sum(), values)
    width = 0.4
    ax.bar(values - width / 2, counts.to_numpy(), width, label=f"observed (n = {counts.sum()})")
    ax.bar(values + width / 2, expected, width, label=f"Poisson, rate {rate:.2f}")
    ax.set_xlabel(xlabel)
    ax.set_ylabel("number of matches")
    ax.legend()
