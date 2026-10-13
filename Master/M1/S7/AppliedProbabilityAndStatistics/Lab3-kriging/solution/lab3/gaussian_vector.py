"""Square roots of a covariance matrix, simulation of a Gaussian vector, and its empirical check."""
import numpy as np


def square_root_eigen(covariance):
    """Return S = P D^(1/2) with `covariance` = P D P^T, so that S S^T equals `covariance`.

    `covariance` is a symmetric positive-definite (d, d) array.
    """
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    return eigenvectors * np.sqrt(eigenvalues)


def square_root_symmetric(covariance):
    """Return the symmetric S = P D^(1/2) P^T, the only symmetric positive-definite S with S S^T = `covariance`."""
    eigenvalues, eigenvectors = np.linalg.eigh(covariance)
    return (eigenvectors * np.sqrt(eigenvalues)) @ eigenvectors.T


def square_root_cholesky(covariance):
    """Return the lower-triangular L with L L^T = `covariance`, which must be positive-definite."""
    return np.linalg.cholesky(covariance)


SQUARE_ROOTS = {
    "eigen": square_root_eigen,
    "symmetric": square_root_symmetric,
    "cholesky": square_root_cholesky,
}


def simulate(rng, size, mean, covariance, method="eigen"):
    """Draw `size` independent vectors of N(`mean`, `covariance`) as a (size, d) array, one per row.

    `rng` is a numpy Generator; `method` names a key of `SQUARE_ROOTS`.
    The draws are mean + S Z with Z made of independent standard normals.
    """
    mean = np.asarray(mean, dtype=float)
    root = SQUARE_ROOTS[method](np.asarray(covariance, dtype=float))
    standard = rng.standard_normal((size, mean.size))
    return mean + standard @ root.T


def empirical_moments(sample):
    """Return the mean vector and the unbiased covariance matrix of the rows of `sample`."""
    return sample.mean(axis=0), np.cov(sample, rowvar=False)


def largest_gap(estimate, target):
    """Return the largest absolute entry of `estimate` - `target`."""
    return float(np.max(np.abs(np.asarray(estimate) - np.asarray(target))))


def covariance_ellipse(mean, covariance, probability=0.95, points=200):
    """Return a (points, 2) outline of the region holding `probability` of a 2-D Gaussian.

    The outline is the image of a circle through a square root of `covariance`;
    the circle's radius is the chi-square quantile with 2 degrees of freedom.
    """
    radius = np.sqrt(-2.0 * np.log(1.0 - probability))
    angle = np.linspace(0.0, 2.0 * np.pi, points)
    circle = radius * np.column_stack([np.cos(angle), np.sin(angle)])
    return np.asarray(mean) + circle @ square_root_eigen(covariance).T
