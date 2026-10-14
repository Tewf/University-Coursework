"""The exponential covariance with a nugget, written as total variance times a correlation, and its conditioning.

Parametrisation: C(h) = s2 [(1 - p) exp(-|h| / range) + p 1{h = 0}], with s2 the
total variance sigma^2 + tau^2 and p = tau^2 / s2 the nugget ratio. It is the
one of Roustant, Ginsbourger and Deville, J. Stat. Softw. 51(1), 2012, sec. 2.3,
which the handout cites; a bounded p makes the likelihood a two-parameter grid.
"""
import numpy as np
from scipy.spatial.distance import cdist


def cross_correlation(points, design, range_, nugget_ratio):
    """Return the (m, n) correlations between `points` (m, d) and `design` (n, d), distinct locations assumed.

    The nugget does not appear: it correlates a location only with itself,
    so between a new point and the design only (1 - p) exp(-h / range) remains.
    """
    return (1 - nugget_ratio) * np.exp(-cdist(points, design) / range_)


def design_correlation(design, range_, nugget_ratio):
    """Return the (n, n) correlation matrix of the design points (n, d): exponential part plus p on the diagonal.

    `nugget_ratio` lies in [0, 1); at 0 the matrix may be numerically singular,
    which `conditioning` measures.
    """
    if not 0 <= nugget_ratio < 1:
        raise ValueError(f"nugget ratio must lie in [0, 1), got {nugget_ratio}")
    return cross_correlation(design, design, range_, nugget_ratio) + nugget_ratio * np.eye(len(design))


def conditioning(matrix):
    """Return (smallest eigenvalue, condition number) of the symmetric `matrix`; the number is inf when the eigenvalue is not positive."""
    eigenvalues = np.linalg.eigvalsh(matrix)
    smallest, largest = eigenvalues[0], eigenvalues[-1]
    return smallest, largest / smallest if smallest > 0 else np.inf
