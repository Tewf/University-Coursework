"""The TP3 command line again, now reporting through a logger instead of print.

It imports the `image_dataset` package from TP3 unchanged; only the driver is
rewritten here, so TP3 stays its own answer. Run it with TP3's solution folder
on the path:

    PYTHONPATH=../../TP3-cli-tool/solution python organise_images_logged.py --help

By default it uses Python's logging module; --own-logger switches to the
Logger class of `own_logger`, which also logs every call of the TP3 functions.
"""
import logging
import os

import click
from tqdm import tqdm
from tqdm.contrib.logging import logging_redirect_tqdm

from image_dataset import checking, finding, mapping, resizing, target
from own_logger.levels import LogLevel
from own_logger.logger import Logger

LEVEL_NAMES = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
DEFAULT_FORMAT = "%(asctime)s %(levelname)s %(name)s: %(message)s"


def make_standard_logger(level_name, log_file, log_format):
    """Configure Python's logging module and return the logger this program uses.

    Messages at `level_name` or above go to `log_file` when it is given, else to
    the console (standard error). `log_format` is a logging format string.
    force=True replaces any configuration made before, so calling this twice in
    one process (as the tests do) does not stack handlers.
    The level is set on this program's logger only. Setting it on the root
    logger (basicConfig(level=...)) also lets in the DEBUG lines of every
    library: Pillow wrote 50 of the 68 lines of a DEBUG run that way.
    """
    logging.basicConfig(format=log_format, filename=log_file, force=True)
    logger = logging.getLogger("organise_images")
    logger.setLevel(level_name)
    return logger


def make_own_logger(level_name, log_file):
    """Return a Logger from own_logger, set up like make_standard_logger.

    On the console it prints through tqdm.write, so the progress bar is redrawn
    below each message instead of being cut through.
    """
    own = Logger(LogLevel[level_name], write_to_console=tqdm.write)
    if log_file is not None:
        own.add_file(log_file)
    return own


@click.command()
@click.argument("source_dir")
@click.argument("target_dir")
@click.option("-H", "--height", default=256, help="Target image height.")
@click.option("-W", "--width", default=256, help="Target image width.")
@click.option("--log-level", type=click.Choice(LEVEL_NAMES), default="INFO",
              help="Lowest level that is written.")
@click.option("--log-file", default=None, help="Write the log to this file, not the console.")
@click.option("--log-format", default=DEFAULT_FORMAT,
              help="Format of a line (Python's logging module only).")
@click.option("--own-logger", is_flag=True, help="Use own_logger.Logger, not logging.")
def main(source_dir, target_dir, height, width, log_level, log_file, log_format,
         own_logger):
    """TP3's dataset builder, reporting through a logger."""
    if own_logger:
        logger = make_own_logger(log_level, log_file)
        # The decorator applied by hand to functions defined elsewhere: the
        # logger only exists once the options are read, so @ cannot be used.
        find_jpg_files = logger.log_calls(finding.find_jpg_files)
        is_corrupted = logger.log_calls(checking.is_corrupted)
        copy_and_resize = logger.log_calls_at(LogLevel.INFO)(resizing.copy_and_resize)
    else:
        logger = make_standard_logger(log_level, log_file, log_format)
        find_jpg_files = finding.find_jpg_files
        is_corrupted = checking.is_corrupted
        copy_and_resize = resizing.copy_and_resize

    logger.info(f"Start: {source_dir} -> {target_dir}, size {width}x{height}")
    if not os.path.isdir(source_dir):
        logger.critical(f"{source_dir} is not a directory, nothing done.")
        raise SystemExit(1)

    jpg_paths = find_jpg_files(source_dir)
    logger.info(f"{len(jpg_paths)} .jpg found.")
    groups = finding.group_by_content(jpg_paths)
    logger.info(f"Found {finding.count_duplicates(groups)} duplicates.")

    if not target.ensure_target_directory(target_dir, click.confirm):
        logger.warning(f"{target_dir} is not empty and the user refused, nothing done.")
        raise SystemExit(1)

    renamed = {}
    index = 1
    # Only Python's logging needs the redirect; the own logger already prints
    # with tqdm.write. Wrapping both keeps one loop.
    with logging_redirect_tqdm():
        for path in tqdm(finding.first_of_each_group(groups), desc="Processing",
                         unit="image"):
            if is_corrupted(path):
                logger.error(f"{path} is corrupted, skipped.")
                continue
            new_path = os.path.join(target_dir, target.image_name(index))
            copy_and_resize(path, new_path, width, height)
            logger.debug(f"{path} -> {new_path}")
            renamed[path] = new_path
            index = index + 1

    mapping_path = mapping.write_mapping(renamed, target_dir)
    logger.info(f"End: {len(renamed)} images written, renaming saved to {mapping_path}.")


if __name__ == "__main__":
    main()  # pylint: disable=no-value-for-parameter
