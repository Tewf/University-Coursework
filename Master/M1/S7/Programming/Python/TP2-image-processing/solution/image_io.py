"""Reading and writing image files as Numpy arrays, through Pillow (questions 1 and 2).

Every other module in this practical works on arrays only; this is the one place
that touches files, so the filters can be reused on images that never were one.
"""
from pathlib import Path

import numpy as np
from PIL import Image


def load_image(path: str | Path) -> np.ndarray:
    """Load the image file at `path` and return its pixels as a Numpy array.

    Takes the path of any file Pillow can open (BMP, JPEG, PNG, ...).
    Returns an array of shape (height, width, 3) and dtype uint8, the last axis
    being the red, green and blue channels. The image is converted to RGB first,
    so a greyscale, palette or RGBA file gives the same shape as a colour one.
    The array is read-only: `np.asarray` shares Pillow's buffer instead of
    copying it, so a caller who wants to edit pixels in place must copy it.
    Raises FileNotFoundError when there is no file at `path`.
    """
    with Image.open(path) as image:
        return np.asarray(image.convert("RGB"))


def save_image(pixels: np.ndarray, path: str | Path) -> None:
    """Write `pixels` to the image file `path`, the format chosen by its extension.

    `pixels` must be uint8, of shape (height, width) for a greyscale image or
    (height, width, 3) for a colour one, which is what every function of this
    practical returns. The folder containing `path` must already exist; an
    existing file at `path` is overwritten.
    Raises ValueError when `pixels` is not uint8: Pillow would otherwise build
    a floating-point image that most formats, JPEG among them, cannot store.
    """
    if pixels.dtype != np.uint8:
        raise ValueError(f"expected a uint8 array, got {pixels.dtype}")
    Image.fromarray(pixels).save(path)
