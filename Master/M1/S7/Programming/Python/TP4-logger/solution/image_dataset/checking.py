"""Tell whether an image file can actually be read."""
from PIL import Image


def is_corrupted(path):
    """Return True when the image at `path` cannot be fully decoded, else False.

    Input: the path of a file (str).
    Output: a bool; this function never raises for a bad image, it reports it.
    Guarantee: an image that passes here can be resized by `resizing.py`.

    The pixels are decoded with load(), not just the header read with open().
    open() alone accepts a JPEG whose second half is missing, because it only
    reads the header; load() is what raises "image file is truncated".
    """
    try:
        with Image.open(path) as image:
            image.load()
    except (OSError, SyntaxError, ValueError):
        # OSError covers both "cannot identify image file" (not an image at all)
        # and "image file is truncated". The other two are what Pillow raises
        # for a few malformed headers, so they are caught for the same reason.
        return True
    return False
