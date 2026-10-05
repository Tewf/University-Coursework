"""Filters that turn one image array into another (questions 3 to 8).

Images are Numpy arrays of uint8, shaped (height, width, 3) for colour and
(height, width) for a single channel, as `image_io.load_image` returns them.
Every filter returns a new array and leaves its input untouched.
"""
import math

import numpy as np

# Weights of the red, green and blue channels in the perceived brightness, as the
# subject gives them. To three decimals they are the ITU-R 601-2 luma weights that
# Pillow's own Image.convert("L") documents and uses; the tests compare the two.
GREY_WEIGHTS = np.array([0.2989, 0.5870, 0.1140])

# The two Sobel kernels: the first responds to horizontal changes of brightness
# (vertical edges), the second to vertical changes (horizontal edges).
SOBEL_HORIZONTAL = np.array([[1, 0, -1],
                             [2, 0, -2],
                             [1, 0, -1]])
SOBEL_VERTICAL = np.array([[1, 2, 1],
                           [0, 0, 0],
                           [-1, -2, -1]])


def to_uint8(values: np.ndarray) -> np.ndarray:
    """Round `values` to the nearest integer, clip them to [0, 255] and return uint8.

    Rounding comes first because `astype` alone truncates: 254.97 would become 254.
    """
    return np.clip(np.rint(values), 0, 255).astype(np.uint8)


def to_greyscale(image: np.ndarray) -> np.ndarray:
    """Return the greyscale version of the colour `image`, still with three channels.

    Takes a (height, width, 3) array. Each pixel's grey level is the weighted sum
    of its channels with GREY_WEIGHTS, rounded. The result has the input's shape,
    dtype uint8, and R = G = B in every pixel, so it can go wherever a colour
    image can.
    """
    grey = image.astype(np.float32) @ GREY_WEIGHTS
    grey = to_uint8(grey)
    return np.stack([grey, grey, grey], axis=-1)


def padding_for_kernel(kernel_shape: tuple[int, int]) -> tuple[tuple[int, int], tuple[int, int]]:
    """Return the zero padding that keeps a convolution's output the input's size.

    For a kernel of shape (m, n), the image needs m - 1 extra rows and n - 1 extra
    columns in total. Returns ((top, bottom), (left, right)) in the form
    `np.pad` takes. For an odd size the two sides are equal, (m - 1) / 2 each.
    For an even size the kernel has no centre and one side gets one more; it
    goes to the top or left, the convention under which `convolve_float` agrees
    with scipy.signal.convolve2d(mode="same").
    """
    rows, columns = kernel_shape
    top = rows // 2
    left = columns // 2
    return (top, rows - 1 - top), (left, columns - 1 - left)


def convolve_float(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    """Convolve `image` with the 2D `kernel`, zero-padded, and return float32 values.

    `image` is (height, width) or (height, width, channels); each channel is
    convolved on its own. The result has the image's shape and is neither
    rounded nor clipped, so it may hold negative values or values above 255:
    this is what a caller needs when it combines several results, as the Sobel
    operator does. The kernel is flipped, which makes this a true convolution
    (scipy.signal.convolve2d agrees with it, see the tests); for a symmetric
    kernel such as a blur the flip changes nothing.
    """
    height, width = image.shape[0], image.shape[1]
    kernel_rows, kernel_columns = kernel.shape
    pad_width = list(padding_for_kernel(kernel.shape))
    if image.ndim == 3:
        pad_width.append((0, 0))  # never pad along the colour channels
    padded = np.pad(image.astype(np.float32), pad_width, mode="constant")

    flipped = kernel[::-1, ::-1]
    result = np.zeros(image.shape, dtype=np.float32)
    # One pass per kernel weight: add the whole image, shifted by that weight's
    # offset and multiplied by it. Same sum as a loop over pixels, but each pass
    # is a single Numpy operation instead of height * width Python steps.
    for i in range(kernel_rows):
        for j in range(kernel_columns):
            result += flipped[i, j] * padded[i:i + height, j:j + width]
    return result


def convolve(image: np.ndarray, kernel: np.ndarray) -> np.ndarray:
    """Convolve the uint8 `image` with the 2D `kernel` and return a uint8 image.

    Same as `convolve_float`, then rounded and clipped back into [0, 255]. The
    intermediate sums are float32, so negative weights cannot wrap around.
    Raises ValueError when `image` is not uint8.
    """
    if image.dtype != np.uint8:
        raise ValueError(f"expected a uint8 image, got {image.dtype}")
    return to_uint8(convolve_float(image, kernel))


def box_blur_kernel(size: int = 3) -> np.ndarray:
    """Return the size x size kernel whose weights are all equal and sum to one."""
    return np.ones((size, size)) / (size * size)


def gaussian_kernel_1d(size: int) -> np.ndarray:
    """Return the one-dimensional Gaussian kernel of length `size`, summing to one.

    The weights are the binomial coefficients C(size - 1, i) divided by
    2 ** (size - 1); size 5 gives [1, 4, 6, 4, 1] / 16.
    Raises ValueError unless `size` is a positive odd integer: an even kernel
    has no centre pixel and would shift the image by half a pixel.
    """
    if size < 1 or size % 2 == 0:
        raise ValueError(f"the kernel size must be a positive odd integer, got {size}")
    weights = [math.comb(size - 1, i) for i in range(size)]
    return np.array(weights) / 2 ** (size - 1)


def gaussian_blur_float(image: np.ndarray, size: int = 5) -> np.ndarray:
    """Blur `image` with a Gaussian of length `size` and return float32 values.

    The 1D kernel is applied along the rows, then along the columns. The
    intermediate result stays in float32, so it is rounded only once.
    """
    kernel = gaussian_kernel_1d(size)
    along_rows = convolve_float(image, kernel.reshape(1, size))
    return convolve_float(along_rows, kernel.reshape(size, 1))


def gaussian_blur(image: np.ndarray, size: int = 5) -> np.ndarray:
    """Blur the uint8 `image` with a Gaussian kernel of odd length `size`.

    Returns a uint8 array of the input's shape. Raises ValueError for an even
    or non-positive `size` (see `gaussian_kernel_1d`).
    """
    return to_uint8(gaussian_blur_float(image, size))


def detect_edges(image: np.ndarray, blur_size: int = 5) -> np.ndarray:
    """Return the edge map of the colour `image`: greyscale, Gaussian blur, then Sobel.

    Takes a (height, width, 3) uint8 array and returns a (height, width) uint8
    array, the gradient magnitude sqrt(gx ** 2 + gy ** 2) clipped to [0, 255]:
    0 where the blurred brightness is flat, bright along edges. The two Sobel
    responses are combined in float32 before any clipping, because each of them
    is negative on one side of every edge. `blur_size` is the Gaussian's length.
    """
    grey = to_greyscale(image)[:, :, 0]  # the three channels are equal, keep one
    blurred = gaussian_blur_float(grey, blur_size)
    gradient_x = convolve_float(blurred, SOBEL_HORIZONTAL)
    gradient_y = convolve_float(blurred, SOBEL_VERTICAL)
    return to_uint8(np.sqrt(gradient_x ** 2 + gradient_y ** 2))
