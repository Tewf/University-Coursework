"""Putting principles into practice: a threshold test on a tumour measurement, its error rates and ROC curve."""
import numpy as np
import pandas as pd


def patients_with_missing_value(table):
    """Return a boolean Series, True for each row of `table` having at least one missing entry."""
    return table.isna().any(axis=1)


def positive_rates(measurement, is_target, threshold):
    """Return (false positive rate, true positive rate) of the test `measurement > threshold`.

    `measurement` is a numeric array; `is_target` a boolean array of the same length,
    True for the cases the test should flag. The first rate is the share of non-target
    cases flagged, the second the share of target cases flagged; both classes must be non-empty.
    """
    positive = np.asarray(measurement) > threshold
    is_target = np.asarray(is_target, dtype=bool)
    return float(positive[~is_target].mean()), float(positive[is_target].mean())


def roc_points(measurement, is_target, thresholds):
    """Return an array of shape (len(thresholds), 2): the (false, true) positive rates at each threshold.

    Computed for all thresholds at once by comparing every case with every threshold.
    """
    positive = np.asarray(measurement)[:, None] > np.asarray(thresholds)[None, :]
    is_target = np.asarray(is_target, dtype=bool)
    return np.column_stack([positive[~is_target].mean(axis=0), positive[is_target].mean(axis=0)])


def plot_roc(ax, points, thresholds):
    """Draw the ROC `points` as a curve with each threshold annotated, and the chance diagonal."""
    ax.plot(points[:, 0], points[:, 1], marker="o", label="threshold test")
    ax.plot([0, 1], [0, 1], color="grey", linestyle="--", label="chance")
    for index, ((false_rate, true_rate), threshold) in enumerate(zip(points, thresholds)):
        if index > 0 and np.array_equal(points[index], points[index - 1]):
            continue  # a threshold that repeats the previous point would only stack its label
        ax.annotate(str(threshold), (false_rate, true_rate), textcoords="offset points", xytext=(5, -10), fontsize=8)
    ax.set_xlabel("false positive rate")
    ax.set_ylabel("true positive rate")
    ax.legend(loc="lower right")


def plot_relative_frequencies(ax, values, label):
    """Draw, on `ax`, the share of `values` taking each distinct value, as bars sorted by value."""
    shares = pd.Series(values).value_counts(normalize=True).sort_index()
    ax.bar(shares.index, shares.to_numpy(), label=label)
    ax.set_ylabel("share of patients")
    ax.legend()
