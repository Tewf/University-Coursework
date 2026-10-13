"""Exercise 0: the working directory and a first random mean."""
import os

import numpy as np


def working_directory():
    """Return the folder in which the interpreter currently looks for files, as a string."""
    return os.getcwd()


def mean_of_uniform_draws(rng, size, low=0.0, high=1.0):
    """Return the mean of `size` independent uniform draws on [`low`, `high`).

    `rng` is a numpy Generator, used and advanced but never re-seeded here.
    """
    return rng.uniform(low, high, size=size).mean()
