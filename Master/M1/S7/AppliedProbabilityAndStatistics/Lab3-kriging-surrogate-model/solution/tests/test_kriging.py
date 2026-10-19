"""Properties the kriging code must keep, on small synthetic designs.

    cd solution && python -m unittest discover tests
"""
import unittest

import numpy as np

import pandas as pd

from lab3 import covariance, likelihood, sequential_design, simulations
from lab3.kriging import KrigingModel


class KrigingProperties(unittest.TestCase):
    def setUp(self):
        rng = np.random.default_rng(0)
        self.design = rng.uniform(-2, 2, size=(25, 2))
        self.values = np.sin(self.design[:, 0]) + 0.5 * self.design[:, 1] + 3

    def test_tiny_nugget_interpolates_with_zero_variance(self):
        model = KrigingModel.fit(self.design, self.values, range_=1.0, nugget_ratio=1e-10)
        mean, variance = model.predict(self.design, with_variance=True)
        np.testing.assert_allclose(mean, self.values, atol=1e-6)
        np.testing.assert_allclose(variance, 0, atol=1e-6 * model.total_variance)

    def test_large_nugget_smooths(self):
        model = KrigingModel.fit(self.design, self.values, range_=1.0, nugget_ratio=0.5)
        self.assertGreater(np.abs(model.predict(self.design) - self.values).max(), 1e-2)

    def test_far_away_prediction_returns_to_the_estimated_mean(self):
        model = KrigingModel.fit(self.design, self.values, range_=0.5, nugget_ratio=1e-6)
        mean, variance = model.predict(np.array([[1e3, 1e3]]), with_variance=True)
        self.assertAlmostEqual(mean[0], model.mean, places=8)
        self.assertGreaterEqual(variance[0], model.total_variance * (1 - 1e-6))

    def test_concentrated_likelihood_matches_the_full_one_at_its_maximisers(self):
        range_, ratio = 1.3, 0.05
        model = KrigingModel.fit(self.design, self.values, range_, ratio)
        full_covariance = model.total_variance * covariance.design_correlation(self.design, range_, ratio)
        residuals = self.values - model.mean
        sign, log_determinant = np.linalg.slogdet(full_covariance)
        full = 0.5 * (len(residuals) * np.log(2 * np.pi) + log_determinant + residuals @ np.linalg.solve(full_covariance, residuals))
        self.assertAlmostEqual(likelihood.concentrated_nll(self.design, self.values, range_, ratio), full, places=8)

    def test_nugget_ratio_out_of_range_is_refused(self):
        with self.assertRaises(ValueError):
            covariance.design_correlation(self.design, 1.0, 1.0)


class DesignProperties(unittest.TestCase):
    def test_latin_hypercube_has_one_point_per_slice(self):
        points = sequential_design.maximin_latin_hypercube(10, np.zeros(2), np.ones(2), np.random.default_rng(1), tries=20)
        for column in points.T:
            self.assertEqual(sorted(np.floor(column * 10).astype(int)), list(range(10)))

    def test_nearest_unused_never_repeats(self):
        pool = np.array([[0.0, 0.0], [1.0, 0.0], [5.0, 5.0]])
        self.assertEqual(sequential_design.nearest_unused(np.zeros((3, 2)), pool), [0, 1, 2])



class CorrelationRatio(unittest.TestCase):
    def test_sees_a_hump_that_the_correlation_misses(self):
        x = np.linspace(-1, 1, 400)
        frame = pd.DataFrame({"x": x, "noise": np.random.default_rng(0).permutation(x), "y": 1 - x**2})
        shares = simulations.correlation_ratios(frame, "y", inputs=["x", "noise"])
        self.assertLess(abs(np.corrcoef(frame["x"], frame["y"])[0, 1]), 0.05)
        self.assertGreater(shares["x"], 0.9)
        self.assertLess(shares["noise"], 0.1)
        self.assertEqual(shares.index[0], "x")

if __name__ == "__main__":
    unittest.main()
