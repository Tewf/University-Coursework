"""Copy an image into the dataset and bring it to a fixed size."""
import shutil

from PIL import Image, ImageOps


def resize_with_padding(image, width, height, padding_color=(0, 0, 0)):
    """Return a copy of `image` that is exactly `width` x `height` pixels.

    Input: a PIL Image, the target size in pixels, the colour of the bands.
    Output: a new RGB Image. The picture is scaled as large as it can be while
    keeping its proportions, centred, and the space left over is filled with
    `padding_color`, so nothing is stretched or cropped.
    ImageOps.pad does exactly this; it is used rather than written by hand.
    """
    # JPEG cannot store transparency or a palette, so the image is made RGB first.
    rgb_image = image.convert("RGB")
    return ImageOps.pad(rgb_image, (width, height), color=padding_color)


def copy_and_resize(source_path, target_path, width, height):
    """Copy the image at `source_path` to `target_path`, then resize it there.

    Input: two file paths and the target size in pixels.
    Output: None. Afterwards `target_path` holds a `width` x `height` JPEG and
    `source_path` is unchanged: the file is copied, never moved, so the source
    dataset survives and the run can be repeated.
    The caller must check the image with checking.is_corrupted first; a bad
    image makes this raise OSError, after leaving a raw copy at `target_path`.
    """
    shutil.copyfile(source_path, target_path)
    with Image.open(target_path) as image:
        resized = resize_with_padding(image, width, height)
    resized.save(target_path, "JPEG")
