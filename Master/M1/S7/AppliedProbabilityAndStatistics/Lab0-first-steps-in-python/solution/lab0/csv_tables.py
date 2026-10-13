"""Reading a CSV file into a DataFrame, shared by the exercises that load data."""
import pandas as pd


def load_table(path):
    """Return the CSV file at `path` as a DataFrame; the path is the caller's, never fixed here."""
    return pd.read_csv(path)
