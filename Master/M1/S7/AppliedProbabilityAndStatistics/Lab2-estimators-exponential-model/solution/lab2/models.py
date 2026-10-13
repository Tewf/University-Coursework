"""The four sampling models of Exercise 1, all built with the same mean, as frozen scipy distributions."""
import numpy as np
from scipy import stats


def bernoulli(mean):
    """Return the Bernoulli law of success probability `mean` (0 < mean < 1)."""
    return stats.bernoulli(mean)


def gaussian(mean):
    """Return the normal law with the given mean and variance mean * (1 - mean)."""
    return stats.norm(loc=mean, scale=np.sqrt(mean * (1 - mean)))


def uniform(mean):
    """Return the uniform law on [0, 2 * mean], whose mean is `mean`."""
    return stats.uniform(loc=0, scale=2 * mean)


def exponential(mean):
    """Return the exponential law of mean `mean`, that is of rate 1 / mean.

    scipy (like numpy) is parametrised by the scale, which is the mean itself.
    """
    return stats.expon(scale=mean)


def models_with_mean(mean):
    """Return {name: frozen law} for the four models, every law having mean `mean`.

    A frozen law gives `.rvs`, `.mean()`, `.var()`, `.pdf` and `.cdf`, so one
    function can serve all four models.
    """
    return {
        "Bernoulli": bernoulli(mean),
        "Gaussian": gaussian(mean),
        "Uniform": uniform(mean),
        "Exponential": exponential(mean),
    }
