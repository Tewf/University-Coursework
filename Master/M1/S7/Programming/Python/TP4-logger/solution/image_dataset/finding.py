"""Find .jpg files in a directory tree and group the ones with identical content."""
import hashlib
import os
from collections import defaultdict


def find_jpg_files(folder):
    """Return the paths of every .jpg file in `folder` and all its subfolders.

    Input: `folder`, the path of a directory (str).
    Output: a list of str paths, each built with os.path.join from `folder`, so
    a relative `folder` gives relative paths. The list is sorted, so two runs on
    the same tree return the same order.
    The extension test ignores case: "photo.JPG" counts, "photo.jpeg" does not.
    Raises NotADirectoryError when `folder` is not an existing directory
    (os.walk would otherwise return nothing and hide the typo).
    """
    if not os.path.isdir(folder):
        raise NotADirectoryError(f"not a directory: {folder}")
    paths = []
    for directory, _subfolders, file_names in os.walk(folder):
        for file_name in file_names:
            if file_name.lower().endswith(".jpg"):
                paths.append(os.path.join(directory, file_name))
    paths.sort()
    return paths


def hash_file(path, chunk_size=65536):
    """Return the SHA-256 hash of the file at `path`, as a hexadecimal str.

    The file is read `chunk_size` bytes at a time, so a large file never has to
    fit in memory. Two files get the same hash when their bytes are identical.
    """
    hasher = hashlib.sha256()
    with open(path, "rb") as file:
        chunk = file.read(chunk_size)
        while chunk:
            hasher.update(chunk)
            chunk = file.read(chunk_size)
    return hasher.hexdigest()


def group_by_content(paths):
    """Group the files of `paths` by their content.

    Input: a list of file paths.
    Output: a dict mapping each content hash to the list of paths that have that
    content, in the order they appear in `paths`. A file with no copy is in a
    list of length 1; a list of length n holds one original and n - 1 duplicates.
    """
    groups = defaultdict(list)
    for path in paths:
        groups[hash_file(path)].append(path)
    return dict(groups)


def count_duplicates(groups):
    """Return how many files in `groups` are extra copies of another file.

    Input: the dict returned by `group_by_content`.
    Output: an int, the sum over all groups of (size - 1). The first file of
    each group is the one kept, so it is not counted.
    """
    total = 0
    for paths in groups.values():
        total = total + len(paths) - 1
    return total


def first_of_each_group(groups):
    """Return one path per group: the first one, i.e. the copy that is kept.

    Output: a sorted list of paths, with no two of them having the same content.
    """
    kept = []
    for paths in groups.values():
        kept.append(paths[0])
    kept.sort()
    return kept
