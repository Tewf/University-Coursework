"""Prepare the target directory and name the files written into it."""
import os


def ensure_target_directory(path, ask_confirmation):
    """Make sure the directory `path` exists and that it is fine to write in it.

    Input: `path`, a directory path (str); `ask_confirmation`, a function that
    takes a message (str) and returns True when the user agrees to go on. It is
    a parameter so this module does not depend on how the question is asked
    (the CLI passes click.confirm, the tests pass a lambda).
    Output: True when the caller may write into `path`, False when the user
    refused. The directory is created, with its parents, when it is missing,
    and `ask_confirmation` is only called when it already holds something.
    Raises NotADirectoryError when `path` exists but is a file.
    """
    if not os.path.exists(path):
        os.makedirs(path)
        return True
    if not os.path.isdir(path):
        raise NotADirectoryError(f"exists and is not a directory: {path}")
    if len(os.listdir(path)) == 0:
        return True
    message = f"Warning: {path} is not empty, files in it may be overwritten. Continue?"
    return ask_confirmation(message)


def image_name(index, digits=5):
    """Return the file name of the `index`-th image, e.g. image_00001.jpg.

    Input: `index`, a non-negative int; `digits`, how many digits to pad to.
    Output: a str. Names sort in the same order as their indexes as long as the
    index has at most `digits` digits (up to 99999 images by default).
    """
    return f"image_{index:0{digits}d}.jpg"
