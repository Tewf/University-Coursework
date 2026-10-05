"""Run every question of the practical on a folder of images and save the results.

    python demo.py                                   # sample_images/ -> output/
    python demo.py --images my_photos --output out --blur-sizes 3 5

The paths are arguments; the library modules never name a folder themselves.
Each filter writes one subfolder of the output folder, one file per image,
in the input's own format. Timings are printed so the cost of larger Gaussian
kernels on the large images can be seen.
"""
import argparse
import time
from functools import partial
from pathlib import Path

import numpy as np

from filters import box_blur_kernel, convolve, detect_edges, gaussian_blur, to_greyscale
from image_io import load_image, save_image

IMAGE_SUFFIXES = {".jpg", ".jpeg", ".png", ".bmp"}


def list_images(folder: Path) -> list[Path]:
    """Return the image files directly inside `folder`, sorted by name."""
    return sorted(path for path in folder.iterdir() if path.suffix.lower() in IMAGE_SUFFIXES)


def apply_to_folder(images: list[Path], output: Path, name: str, image_filter) -> None:
    """Apply `image_filter` to each image and save it under output/name/; print the time."""
    folder = output / name
    folder.mkdir(parents=True, exist_ok=True)
    start = time.perf_counter()
    for path in images:
        save_image(image_filter(load_image(path)), folder / path.name)
    print(f"{name:<12} {len(images)} images in {time.perf_counter() - start:6.2f} s -> {folder}")


def main() -> None:
    """Parse the command line and run questions 1, 3, 6, 7 and 8 in order."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--images", type=Path, default=Path("sample_images"))
    parser.add_argument("--output", type=Path, default=Path("output"))
    parser.add_argument("--blur-sizes", type=int, nargs="+", default=[3, 5, 7, 9])
    parser.add_argument("--show", type=Path, default=None,
                        help="an image whose array is printed (question 1); "
                             "defaults to small_image.bmp in the images folder")
    arguments = parser.parse_args()

    # Question 1: load an image and display its array.
    shown = arguments.show or arguments.images / "small_image.bmp"
    if shown.exists():
        pixels = load_image(shown)
        print(f"{shown}: shape {pixels.shape}, dtype {pixels.dtype}")
        with np.printoptions(threshold=pixels.size):  # print every value, not "..."
            print(pixels)

    images = list_images(arguments.images)
    apply_to_folder(images, arguments.output, "greyscale", to_greyscale)            # Q3
    # partial(f, x=...) is f with that argument already filled in, so each filter
    # below is a function of the image alone, which is what apply_to_folder calls.
    box_blur = partial(convolve, kernel=box_blur_kernel(3))
    apply_to_folder(images, arguments.output, "box_blur", box_blur)                   # Q6
    for size in arguments.blur_sizes:                                                 # Q7
        apply_to_folder(images, arguments.output, f"gaussian_{size}",
                        partial(gaussian_blur, size=size))
    apply_to_folder(images, arguments.output, "edges", detect_edges)                  # Q8


if __name__ == "__main__":
    main()
