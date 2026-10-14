"""Kriging: an exponential covariance of the distance, conditioning of a Gaussian vector, fitting of its range."""
import numpy as np

EARTH_RADIUS_KM = 6378.137


def great_circle_km(points_a, points_b):
    """Return the (len(a), len(b)) matrix of haversine distances in km between two sets of points.

    Each set is an array with fields `lon` and `lat` in degrees.
    """
    lon_a, lat_a = np.radians(points_a["lon"])[:, None], np.radians(points_a["lat"])[:, None]
    lon_b, lat_b = np.radians(points_b["lon"])[None, :], np.radians(points_b["lat"])[None, :]
    half_chord = (np.sin((lat_b - lat_a) / 2) ** 2
                  + np.cos(lat_a) * np.cos(lat_b) * np.sin((lon_b - lon_a) / 2) ** 2)
    return 2 * EARTH_RADIUS_KM * np.arcsin(np.sqrt(half_chord))


def exponential_covariance(distance_km, range_km, variance, coincident_km):
    """Return variance * exp(-distance / range) elementwise, set to `variance` below `coincident_km`.

    The cut makes two stations closer than `coincident_km` share the same reading.
    """
    covariance = variance * np.exp(-np.asarray(distance_km) / range_km)
    return np.where(np.asarray(distance_km) < coincident_km, variance, covariance)


def covariance_between(points_a, points_b, range_km, variance, coincident_km):
    """Return the (len(a), len(b)) covariances of the process between two sets of points."""
    return exponential_covariance(great_circle_km(points_a, points_b), range_km, variance, coincident_km)


def negative_log_likelihood(range_km, stations, variance, coincident_km):
    """Return minus the Gaussian log-likelihood of the stations' temperatures.

    The mean is the average temperature, shared by all stations; the covariance is
    the exponential one with the given `range_km`.
    """
    centred = stations["temperature"] - stations["temperature"].mean()
    covariance = covariance_between(stations, stations, range_km, variance, coincident_km)
    _, log_determinant = np.linalg.slogdet(covariance)
    quadratic = centred @ np.linalg.solve(covariance, centred)
    return 0.5 * (len(centred) * np.log(2 * np.pi) + log_determinant + quadratic)


def fit_range(stations, candidate_ranges_km, variance, coincident_km):
    """Return the best range among the candidates and the matching curve of minus log-likelihood."""
    curve = np.array([negative_log_likelihood(r, stations, variance, coincident_km)
                      for r in candidate_ranges_km])
    return candidate_ranges_km[np.argmin(curve)], curve


def krige(stations, targets, range_km, variance, coincident_km):
    """Return the conditional mean and variance of the temperature at `targets` given the stations.

    The unconditional mean is the average temperature; the covariance is the exponential one.
    Both results are 1-D arrays with one entry per target; rounding noise below zero in the variance is clipped to 0.
    """
    mean = stations["temperature"].mean()
    station_covariance = covariance_between(stations, stations, range_km, variance, coincident_km)
    cross_covariance = covariance_between(targets, stations, range_km, variance, coincident_km)
    weights = np.linalg.solve(station_covariance, cross_covariance.T)
    conditional_mean = mean + weights.T @ (stations["temperature"] - mean)
    conditional_variance = variance - np.sum(cross_covariance * weights.T, axis=1)
    return conditional_mean, np.maximum(conditional_variance, 0.0)
