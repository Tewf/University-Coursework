"""Building a design one simulation at a time: a maximin Latin hypercube to start, then a rule to pick the next run.

The simulator cannot be run here, so every design is drawn from a pool of
runs already made: a wanted point is replaced by the nearest unused run.
"""
import numpy as np
from scipy.spatial.distance import cdist, pdist
from scipy.stats import qmc

from .design_space import standardised_split
from .kriging import KrigingModel
from .likelihood import concentrated_nll, grid_minimiser, likelihood_grid
from .validation import root_mean_squared_error


def maximin_latin_hypercube(size, lower, upper, rng, tries=200):
    """Return `size` points in the box [lower, upper] (arrays of length d), a Latin hypercube with the largest minimum distance.

    Of `tries` random Latin hypercubes, the one whose closest pair of points is
    farthest apart is kept: the maximin criterion (Johnson, Moore and Ylvisaker,
    J. Stat. Plan. Inference 26, 1990) by random restarts. scipy's own option,
    `optimization="random-cd"`, minimises a discrepancy instead, a different
    criterion, which is why it is not used.
    """
    sampler = qmc.LatinHypercube(d=len(lower), seed=rng)
    best, best_gap = None, -np.inf
    for _ in range(tries):
        unit = sampler.random(size)
        gap = pdist(unit).min()
        if gap > best_gap:
            best, best_gap = unit, gap
    return qmc.scale(best, lower, upper)


def nearest_unused(points, pool):
    """Return, for each row of `points`, the index of its nearest row of `pool`, each pool row used at most once, in order."""
    distances = cdist(points, pool)
    chosen = []
    for row in distances:
        row = row.copy()
        row[chosen] = np.inf
        chosen.append(int(np.argmin(row)))
    return chosen


def largest_variance(model, candidates, rng):
    """Return the position in `candidates` (m, d) where `model` predicts the largest variance; `rng` is unused."""
    return int(np.argmax(model.predict(candidates, with_variance=True)[1]))


def uniformly_at_random(model, candidates, rng):
    """Return a position in `candidates` drawn uniformly by `rng`; `model` is unused."""
    return int(rng.integers(len(candidates)))


def grow_design(pool_points, pool_values, initial, added, range_, nugget_ratio, rule, test_points, test_values, rng):
    """Add `added` pool runs to the design `initial` (pool indices), one at a time, and score the model after each.

    `rule(model, candidates, rng)` picks the next run among the unused pool
    points. Range and nugget ratio stay fixed; the mean and total variance are
    re-estimated at each step. Returns (design indices in order of addition,
    test RMSE for 0, 1, ..., `added` added runs). The test runs must not be in
    the pool, or the score would measure memory instead of prediction.
    """
    design = list(initial)
    model = KrigingModel.fit(pool_points[design], pool_values[design], range_, nugget_ratio)
    errors = [root_mean_squared_error(model.predict(test_points), test_values)]
    for _ in range(added):
        unused = np.setdiff1d(np.arange(len(pool_points)), design)
        design.append(int(unused[rule(model, pool_points[unused], rng)]))
        model = KrigingModel.fit(pool_points[design], pool_values[design], range_, nugget_ratio)
        errors.append(root_mean_squared_error(model.predict(test_points), test_values))
    return design, np.array(errors)


def compare_rules(frame, inputs, target, pool_size, initial_size, added, ranges, nugget_ratios, rng, random_repeats=1):
    """Run one comparison of the two rules on a fresh split of `frame`; return (variance-rule errors, random-rule errors).

    One repetition: split into a pool of `pool_size` runs and held-out runs,
    standardise on the pool, start from a maximin Latin hypercube of
    `initial_size` runs, fit range and ratio once on it by concentrated
    likelihood over the grid, then grow the design by `added` runs with each
    rule. The random rule is run `random_repeats` times from the same start,
    so its result is a (random_repeats, added + 1) array; the other is (added + 1,).
    """
    split = standardised_split(frame, inputs, target, pool_size, rng)
    pool_points, pool_values = split.train_points, split.train_values
    wanted = maximin_latin_hypercube(initial_size, pool_points.min(axis=0), pool_points.max(axis=0), rng)
    initial = nearest_unused(wanted, pool_points)
    scores = likelihood_grid(concentrated_nll, pool_points[initial], pool_values[initial], ranges, nugget_ratios)
    range_, ratio, _, _ = grid_minimiser(scores, ranges, nugget_ratios)
    grow = lambda rule: grow_design(pool_points, pool_values, initial, added, range_, ratio, rule, split.test_points, split.test_values, rng)[1]
    return grow(largest_variance), np.array([grow(uniformly_at_random) for _ in range(random_repeats)])
