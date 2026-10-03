"""Contract tests for image_io.py, one test per clause of its docstrings.

The files written go to pytest's `tmp_path`, so nothing lands in the project.
"""
from pathlib import Path

import numpy as np
import pytest
from PIL import Image

from image_io import load_image, save_image

SMALL_IMAGE = Path(__file__).parent / "sample_images" / "small_image.bmp"


def test_load_image_returns_height_width_three_uint8():
    """The provided 10 x 10 bitmap comes back as a (10, 10, 3) uint8 array."""
    pixels = load_image(SMALL_IMAGE)
    assert pixels.shape == (10, 10, 3)
    assert pixels.dtype == np.uint8


def test_load_image_gives_three_channels_for_a_greyscale_file(tmp_path):
    """A single-channel file is converted, so the shape promise holds for it too."""
    path = tmp_path / "grey.png"
    Image.new("L", (4, 3), color=100).save(path)
    pixels = load_image(path)
    assert pixels.shape == (3, 4, 3)
    assert (pixels == 100).all()


def test_load_image_returns_a_read_only_array():
    """The docstring warns the array is read-only; it is."""
    pixels = load_image(SMALL_IMAGE)
    with pytest.raises(ValueError):
        pixels[0, 0, 0] = 1


def test_load_image_raises_on_a_missing_file(tmp_path):
    """No file, FileNotFoundError."""
    with pytest.raises(FileNotFoundError):
        load_image(tmp_path / "missing.png")


@pytest.mark.parametrize("shape", [(5, 7), (5, 7, 3)])
def test_save_then_load_gives_back_the_same_pixels(tmp_path, shape):
    """A lossless round trip: grey and colour arrays survive a save to PNG."""
    rng = np.random.default_rng(0)
    pixels = rng.integers(0, 256, size=shape, dtype=np.uint8)
    path = tmp_path / "round_trip.png"
    save_image(pixels, path)
    reloaded = load_image(path)
    if len(shape) == 2:
        reloaded = reloaded[:, :, 0]  # load_image always returns three channels
    assert np.array_equal(reloaded, pixels)


def test_save_image_refuses_a_float_array(tmp_path):
    """A float array is refused before Pillow sees it."""
    with pytest.raises(ValueError):
        save_image(np.zeros((2, 2, 3)), tmp_path / "float.png")
