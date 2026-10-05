"""Contract tests for filters.py.

The convolution is checked against scipy.signal.convolve2d, which the course's
environment already provides: an independent implementation agreeing on random
inputs is a stronger check than expected values worked out by hand.
"""
import numpy as np
import pytest
from PIL import Image
from scipy.signal import convolve2d

from filters import (box_blur_kernel, convolve, convolve_float, detect_edges,
                     gaussian_blur, gaussian_kernel_1d, padding_for_kernel, to_greyscale)

RNG = np.random.default_rng(42)


def random_image(height: int = 12, width: int = 9) -> np.ndarray:
    """A random colour image, uint8, the shape load_image returns."""
    return RNG.integers(0, 256, size=(height, width, 3), dtype=np.uint8)


def test_greyscale_keeps_the_shape_and_equalises_the_channels():
    image = random_image()
    grey = to_greyscale(image)
    assert grey.shape == image.shape and grey.dtype == np.uint8
    assert (grey[:, :, 0] == grey[:, :, 1]).all() and (grey[:, :, 1] == grey[:, :, 2]).all()


def test_greyscale_of_pure_colours_is_their_weight():
    """Pure red, green, blue and white give 0.2989, 0.5870, 0.1140 and 0.9999 times 255."""
    image = np.array([[[255, 0, 0], [0, 255, 0], [0, 0, 255], [255, 255, 255]]], dtype=np.uint8)
    assert to_greyscale(image)[0, :, 0].tolist() == [76, 150, 29, 255]


def test_greyscale_is_within_one_level_of_pillow():
    """Pillow's convert("L") uses the same weights to three decimals."""
    image = random_image(40, 30)
    pillow_grey = np.asarray(Image.fromarray(image).convert("L")).astype(int)
    assert np.abs(to_greyscale(image)[:, :, 0].astype(int) - pillow_grey).max() <= 1


@pytest.mark.parametrize("shape, expected", [((3, 3), ((1, 1), (1, 1))),
                                             ((5, 3), ((2, 2), (1, 1))),
                                             ((1, 5), ((0, 0), (2, 2))),
                                             ((4, 2), ((2, 1), (1, 0)))])
def test_padding_adds_kernel_size_minus_one(shape, expected):
    assert padding_for_kernel(shape) == expected


@pytest.mark.parametrize("kernel_shape", [(3, 3), (5, 5), (1, 7), (7, 1), (4, 2)])
def test_convolve_float_matches_scipy(kernel_shape):
    """Same values as scipy's 'same'-size, zero-filled convolution, odd and even kernels."""
    grey = RNG.integers(0, 256, size=(11, 13)).astype(np.float32)
    kernel = RNG.normal(size=kernel_shape)
    expected = convolve2d(grey, kernel, mode="same", boundary="fill", fillvalue=0)
    assert np.allclose(convolve_float(grey, kernel), expected, atol=1e-2)


def test_convolve_works_on_each_channel_separately():
    image = random_image()
    kernel = RNG.normal(size=(3, 3))
    whole = convolve_float(image, kernel)
    for channel in range(3):
        assert np.allclose(whole[:, :, channel], convolve_float(image[:, :, channel], kernel))


def test_convolve_with_the_identity_kernel_changes_nothing():
    image = random_image()
    identity = np.zeros((3, 3))
    identity[1, 1] = 1
    assert np.array_equal(convolve(image, identity), image)


def test_convolve_clips_instead_of_wrapping_around():
    """A negative result becomes 0, not 256 minus something."""
    image = np.full((5, 5, 3), 200, dtype=np.uint8)
    result = convolve(image, -np.ones((1, 1)))
    assert result.dtype == np.uint8 and (result == 0).all()


def test_convolve_refuses_a_float_image():
    with pytest.raises(ValueError):
        convolve(np.zeros((4, 4, 3)), box_blur_kernel(3))


def test_box_blur_keeps_a_flat_image_flat_away_from_the_border():
    image = np.full((6, 6, 3), 90, dtype=np.uint8)
    blurred = convolve(image, box_blur_kernel(3))
    assert (blurred[1:-1, 1:-1] == 90).all()
    assert blurred[0, 0, 0] == 40  # corner: 4 of 9 neighbours are padding zeros


@pytest.mark.parametrize("size", [1, 3, 5, 7, 9])
def test_gaussian_kernel_is_binomial_and_sums_to_one(size):
    kernel = gaussian_kernel_1d(size)
    assert kernel.shape == (size,) and kernel.sum() == pytest.approx(1)
    assert np.allclose(kernel, kernel[::-1])


def test_gaussian_kernel_of_size_five_is_the_worked_example():
    assert np.allclose(gaussian_kernel_1d(5), np.array([1, 4, 6, 4, 1]) / 16)


@pytest.mark.parametrize("size", [0, 4, -3])
def test_gaussian_kernel_refuses_even_or_non_positive_sizes(size):
    with pytest.raises(ValueError):
        gaussian_kernel_1d(size)


def test_separable_gaussian_equals_the_full_2d_kernel():
    """Rows then columns gives the same image as the outer-product 2D kernel at once."""
    image = random_image(20, 17)
    kernel_1d = gaussian_kernel_1d(5)
    kernel_2d = np.outer(kernel_1d, kernel_1d)
    difference = gaussian_blur(image, 5).astype(int) - convolve(image, kernel_2d).astype(int)
    assert np.abs(difference).max() <= 1  # one rounding apart at most


def test_detect_edges_is_zero_on_a_flat_image_away_from_the_border():
    image = np.full((15, 15, 3), 120, dtype=np.uint8)
    edges = detect_edges(image, blur_size=3)
    assert edges.shape == (15, 15) and edges.dtype == np.uint8
    assert (edges[3:-3, 3:-3] == 0).all()


def test_detect_edges_finds_both_sides_of_a_stripe():
    """A bright vertical stripe has a dark-to-bright and a bright-to-dark edge.

    Each gives a Sobel response of opposite sign; the magnitude must see both.
    Clipping each response at zero before combining them would lose one side.
    """
    image = np.zeros((20, 20, 3), dtype=np.uint8)
    image[:, 8:12] = 255
    row = detect_edges(image, blur_size=3)[10]
    assert row[7] > 100 and row[12] > 100   # both edges bright
    assert row[2] == 0 and row[17] == 0     # flat regions dark
