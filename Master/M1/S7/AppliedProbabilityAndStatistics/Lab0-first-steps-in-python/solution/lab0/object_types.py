"""Exercise 2: what `type` tells about an object, and vectorised versus looped sums."""
import numpy as np


def type_name(value):
    """Return the name of the type of `value`, e.g. "int64" for a numpy integer or "list"."""
    return type(value).__name__


def sum_above_vectorised(values, threshold):
    """Return the sum of the entries of `values` strictly greater than `threshold`, without a loop."""
    values = np.asarray(values)
    return values[values > threshold].sum()


def sum_above_loop(values, threshold):
    """Same result as `sum_above_vectorised`, written as an explicit loop (kept for comparison)."""
    total = 0
    for index in range(len(values)):
        if values[index] > threshold:
            total = total + values[index]
    return total
