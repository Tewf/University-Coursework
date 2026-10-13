"""Law of large numbers and central limit theorem by simulation, for any frozen scipy law."""
import numpy as np
import pandas as pd
from scipy import stats



def running_means(sample):
    """Return the means of the first k values of the 1-D `sample`, for k = 1..len(sample)."""
    sample = np.asarray(sample, dtype=float)
    return np.cumsum(sample) / np.arange(1, sample.size + 1)


def half_maximum(sample):
    """Return 0.5 * the maximum of the first k values of `sample`, for every k.

    Estimates the mean of a uniform law on [0, theta] (that mean is theta / 2).
    """
    return 0.5 * np.maximum.accumulate(np.asarray(sample, dtype=float))


def sample_means(law, sample_size, replications, rng):
    """Return the means of `replications` independent samples of size `sample_size` from `law`.

    The samples are drawn as one (replications, sample_size) matrix with one
    sample per row; `rng` is a numpy Generator, advanced by the draw.
    """
    matrix = law.rvs(size=(replications, sample_size), random_state=rng)
    return matrix.mean(axis=1)


def normal_approximation(law, sample_size):
    """Return the frozen normal law that the central limit theorem gives for the mean of `sample_size` draws of `law`."""
    return stats.norm(loc=law.mean(), scale=np.sqrt(law.var() / sample_size))


def clt_summary(means, law, sample_size):
    """Compare simulated sample `means` with the normal approximation of `law`.

    Returns a Series: the mean and standard deviation of the means, the
    standard deviation the theorem predicts, the skewness of the means and the
    Kolmogorov distance (largest gap between their empirical and the normal
    distribution function).
    """
    target = normal_approximation(law, sample_size)
    return pd.Series({
        "mean of means": means.mean(),
        "sd of means": means.std(ddof=1),
        "sd predicted": target.std(),
        "skewness": stats.skew(means),
        "kolmogorov": stats.kstest(means, target.cdf).statistic,
    })


def kolmogorov_grid(build_law, means_grid, sample_sizes, replication_counts, rng):
    """Return the Kolmogorov distance of the normal approximation over a grid, as a DataFrame.

    `build_law(mean)` returns a frozen law of that mean (for example
    `models.bernoulli`); the grid is the product of `means_grid`,
    `sample_sizes` and `replication_counts`, one row per combination.
    """
    rows = []
    for mean in means_grid:
        law = build_law(mean)
        for sample_size in sample_sizes:
            for replications in replication_counts:
                means = sample_means(law, sample_size, replications, rng)
                gap = clt_summary(means, law, sample_size)["kolmogorov"]
                rows.append({"p": mean, "n": sample_size, "N": replications, "kolmogorov": gap})
    return pd.DataFrame(rows)


def lattice_bins(sample_size, low, high):
    """Return histogram edges centred on the values k / sample_size lying between `low` and `high`.

    A mean of 0/1 draws only takes those values; one bin per value avoids the
    comb pattern that arbitrary bins draw.
    """
    first, last = int(np.floor(low * sample_size)), int(np.ceil(high * sample_size))
    return (np.arange(first, last + 2) - 0.5) / sample_size


def draw_samples(laws, sample_size, rng):
    """Return {name: one sample of `sample_size` values} for each law of the dict `laws`."""
    return {name: law.rvs(size=sample_size, random_state=rng) for name, law in laws.items()}


def average_absolute_error(law, statistic, sample_sizes, replications, rng):
    """Return the mean absolute error of `statistic` as an estimator of the mean of `law`, per sample size.

    `statistic` maps a (replications, k) matrix to one value per row, for
    example `lambda m: m.mean(axis=1)`. Each size uses fresh samples; the
    result is a Series indexed by size.
    """
    errors = {}
    for size in sample_sizes:
        matrix = law.rvs(size=(replications, size), random_state=rng)
        errors[size] = np.abs(statistic(matrix) - law.mean()).mean()
    return pd.Series(errors)
