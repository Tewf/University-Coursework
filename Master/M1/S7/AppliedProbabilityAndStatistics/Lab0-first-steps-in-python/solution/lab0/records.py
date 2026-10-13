"""Exercise 3: a record stored as a dict of columns, then as a DataFrame."""
import pandas as pd


def replace_entry(record, key, position, new_value):
    """Return a copy of `record` (a dict of lists) whose `key` column has `new_value` at `position`.

    The input dict and its lists are left untouched.
    """
    updated = {name: list(column) for name, column in record.items()}
    updated[key][position] = new_value
    return updated


def as_table(record):
    """Return `record`, a dict of equal-length lists, as a DataFrame: keys become column names."""
    return pd.DataFrame(record)
