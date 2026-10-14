"""Turning simulator inputs into points of a unitless design space: the train/test split and the standardisation."""
from dataclasses import dataclass

import numpy as np
import pandas as pd


def split_train_test(frame, train_size, rng):
    """Return (train, test), a random partition of the rows of `frame` with `train_size` rows in train.

    Rows are drawn without replacement by the numpy Generator `rng`; both
    parts keep the original index, so a row can be traced back to its run.
    """
    chosen = rng.choice(frame.index.to_numpy(), size=train_size, replace=False)
    return frame.loc[chosen], frame.drop(index=chosen)


def regular_grid(points, size):
    """Return ((x values, y values), grid points) for a size x size grid spanning the box of the 2-column `points`.

    The axis values are 1-D arrays for contour plots; the grid points are a
    (size * size, 2) array whose rows follow `np.meshgrid`, so a prediction on
    them reshapes to (size, size).
    """
    x_values = np.linspace(points[:, 0].min(), points[:, 0].max(), size)
    y_values = np.linspace(points[:, 1].min(), points[:, 1].max(), size)
    x_grid, y_grid = np.meshgrid(x_values, y_values)
    return (x_values, y_values), np.column_stack([x_grid.ravel(), y_grid.ravel()])


@dataclass(frozen=True)
class Standardiser:
    """Centre and scale columns with statistics estimated once, on the training rows only.

    `means` and `deviations` are Series indexed by column name; deviations
    use n - 1. Applying the same object to the test rows is what keeps their
    distribution out of the preprocessing.
    """
    means: pd.Series
    deviations: pd.Series

    @classmethod
    def fit(cls, frame, columns):
        """Return the Standardiser of `columns` estimated on the rows of `frame`."""
        return cls(frame[columns].mean(), frame[columns].std(ddof=1))

    def transform(self, frame):
        """Return the standardised columns of `frame` as an (n, d) float array, columns in fitting order."""
        columns = self.means.index
        return ((frame[columns] - self.means) / self.deviations).to_numpy(dtype=float)

    def inverse(self, points):
        """Return the (n, d) array `points` of standardised coordinates back in the original units."""
        return np.asarray(points) * self.deviations.to_numpy() + self.means.to_numpy()


@dataclass(frozen=True)
class StandardisedSplit:
    """Training and test runs as arrays ready for kriging, with the Standardiser fitted on the training runs."""
    train_points: np.ndarray
    train_values: np.ndarray
    test_points: np.ndarray
    test_values: np.ndarray
    standardiser: Standardiser


def standardised_split(frame, inputs, target, train_size, rng):
    """Split `frame` at random with `train_size` training runs and standardise `inputs` on the training runs only.

    Returns a StandardisedSplit whose values are the `target` column.
    """
    train, test = split_train_test(frame, train_size, rng)
    standardiser = Standardiser.fit(train, inputs)
    return StandardisedSplit(standardiser.transform(train), train[target].to_numpy(),
                             standardiser.transform(test), test[target].to_numpy(), standardiser)
