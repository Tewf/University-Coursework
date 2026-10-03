"""Questions 2 to 4: finding .jpg files and grouping duplicates."""
import os

import pytest

from image_dataset.finding import (count_duplicates, find_jpg_files,
                                   first_of_each_group, group_by_content, hash_file)


def test_finds_every_jpg_and_nothing_else(sample_tree):
    root, expected = sample_tree
    paths = find_jpg_files(root)
    assert len(paths) == expected["jpg_found"]
    assert all(path.lower().endswith(".jpg") for path in paths)
    assert any(path.endswith(".JPG") for path in paths)
    assert all(path.startswith(root) for path in paths)
    assert paths == sorted(paths)


def test_missing_folder_is_an_error(tmp_path):
    with pytest.raises(NotADirectoryError):
        find_jpg_files(os.path.join(tmp_path, "does-not-exist"))


def test_duplicates_are_grouped(sample_tree):
    root, expected = sample_tree
    groups = group_by_content(find_jpg_files(root))
    assert count_duplicates(groups) == expected["duplicates"]
    kept = first_of_each_group(groups)
    assert len(kept) == expected["jpg_found"] - expected["duplicates"]
    assert len({hash_file(path) for path in kept}) == len(kept)


def test_no_duplicates_counts_zero(tmp_path):
    first = os.path.join(tmp_path, "a.jpg")
    second = os.path.join(tmp_path, "b.jpg")
    with open(first, "wb") as file:
        file.write(b"one")
    with open(second, "wb") as file:
        file.write(b"two")
    assert count_duplicates(group_by_content([first, second])) == 0
