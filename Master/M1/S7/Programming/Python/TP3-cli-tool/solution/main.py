"""Command line: build a clean, resized, duplicate-free image dataset from a folder.

Run `python main.py --help` for the usage. All the work is done by the
`image_dataset` package; this file only reads the arguments, shows progress
and prints what happened.
"""
import os
import sys

import click
from tqdm import tqdm

from image_dataset.checking import is_corrupted
from image_dataset.finding import (count_duplicates, find_jpg_files,
                                   first_of_each_group, group_by_content)
from image_dataset.mapping import write_mapping
from image_dataset.resizing import copy_and_resize
from image_dataset.target import ensure_target_directory, image_name


# click turns this function into a command: each decorator adds an argument or
# an option, and the docstring becomes the description shown by --help.
@click.command()
@click.argument("source_dir")
@click.argument("target_dir")
@click.option("-H", "--height", default=256, help="Target image height.")
@click.option("-W", "--width", default=256, help="Target image width.")
def main(source_dir, target_dir, height, width):
    """Searches all directories & sub-directories in SOURCE_DIR
    recursively for .jpg files. Creates new padded images at
    desired size in TARGET_DIR.
    """
    if not os.path.isdir(source_dir):
        raise click.BadParameter(f"{source_dir} is not a directory.",
                                 param_hint="SOURCE_DIR")

    jpg_paths = find_jpg_files(source_dir)
    click.echo(f"{len(jpg_paths)} .jpg found.")
    groups = group_by_content(jpg_paths)
    click.echo(f"Found {count_duplicates(groups)} duplicates.")

    if not ensure_target_directory(target_dir, click.confirm):
        raise click.Abort()

    mapping = {}
    index = 1
    for path in tqdm(first_of_each_group(groups), desc="Processing", unit="image"):
        if is_corrupted(path):
            # tqdm.write prints above the bar instead of through it, so the bar
            # is redrawn intact underneath the message.
            tqdm.write(f"Error: {path} is corrupted, skipped.", file=sys.stderr)
            continue
        new_path = os.path.join(target_dir, image_name(index))
        copy_and_resize(path, new_path, width, height)
        mapping[path] = new_path
        index = index + 1

    mapping_path = write_mapping(mapping, target_dir)
    click.echo(f"Wrote {len(mapping)} images of {width}x{height} to {target_dir}, "
               f"and the renaming to {mapping_path}.")


if __name__ == "__main__":
    main()  # pylint: disable=no-value-for-parameter  (click fills the arguments)
