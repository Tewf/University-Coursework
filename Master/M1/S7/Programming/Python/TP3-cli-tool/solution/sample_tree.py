"""Build a small folder of images to run the CLI on, since no dataset ships with the TP.

The tree holds real JPEG images drawn with Pillow, exact copies of some of them
in other subfolders, one JPEG cut in half and one text file named .jpg, plus a
.png and a .txt that the search must ignore. Everything is generated, so nothing
here is committed but this script.

    python sample_tree.py build/sample-images
"""
import os
import shutil

import click
from PIL import Image, ImageDraw

# Sizes cycled through, so the images are landscape, portrait and square.
SIZES = [(320, 240), (200, 400), (300, 300), (640, 360)]


def draw_image(index, size):
    """Return a PIL Image of `size` that differs from every other `index`.

    The background colour and the position of a white square both depend on
    `index`, so two different indexes never produce the same bytes.
    """
    colour = ((index * 70) % 256, (index * 130) % 256, (index * 200) % 256)
    image = Image.new("RGB", size, colour)
    draw = ImageDraw.Draw(image)
    left = 10 + index * 7
    draw.rectangle([left, 10, left + 40, 50], fill=(255, 255, 255))
    return image


def build_sample_tree(root, image_count=12, duplicate_count=4):
    """Create the sample tree under `root` and return what it contains.

    Input: `root`, a directory that must not exist yet; `image_count` distinct
    images (at least 1); `duplicate_count` extra copies (at most image_count).
    Output: a dict of what a correct run should report:
    "jpg_found", "duplicates", "corrupted" and "valid_unique".
    Raises FileExistsError when `root` already exists, so a previous tree is
    never mixed with a new one.
    """
    os.makedirs(root)
    folders = [root, os.path.join(root, "outdoor"), os.path.join(root, "outdoor", "2024"),
               os.path.join(root, "indoor")]
    for folder in folders[1:]:
        os.makedirs(folder, exist_ok=True)

    image_paths = []
    for index in range(image_count):
        folder = folders[index % len(folders)]
        # One upper-case extension, to show the search does not depend on case.
        extension = ".JPG" if index == 0 else ".jpg"
        path = os.path.join(folder, f"photo_{index:02d}{extension}")
        draw_image(index, SIZES[index % len(SIZES)]).save(path, "JPEG")
        image_paths.append(path)

    for index in range(duplicate_count):
        copy_folder = folders[(index + 1) % len(folders)]
        shutil.copyfile(image_paths[index], os.path.join(copy_folder, f"copy_of_{index:02d}.jpg"))

    # A real JPEG with the second half of its bytes missing.
    truncated_path = os.path.join(root, "indoor", "truncated.jpg")
    draw_image(image_count + 1, (400, 300)).save(truncated_path, "JPEG")
    with open(truncated_path, "rb") as file:
        data = file.read()
    with open(truncated_path, "wb") as file:
        file.write(data[: len(data) // 2])

    with open(os.path.join(root, "outdoor", "not_an_image.jpg"), "w", encoding="utf-8") as file:
        file.write("This is text, saved with a .jpg name.\n")

    # Two files the search must skip.
    draw_image(image_count + 2, (100, 100)).save(os.path.join(root, "diagram.png"), "PNG")
    with open(os.path.join(root, "README.txt"), "w", encoding="utf-8") as file:
        file.write("Sample tree for the TP3 command line.\n")

    return {"jpg_found": image_count + duplicate_count + 2,
            "duplicates": duplicate_count,
            "corrupted": 2,
            "valid_unique": image_count}


@click.command()
@click.argument("root")
def main(root):
    """Create the sample image tree in ROOT, which must not exist yet."""
    expected = build_sample_tree(root)
    click.echo(f"Built {root}: {expected}")


if __name__ == "__main__":
    main()  # pylint: disable=no-value-for-parameter
