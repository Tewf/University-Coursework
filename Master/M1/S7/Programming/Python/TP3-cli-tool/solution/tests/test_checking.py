"""Question 5: telling a readable image from a corrupted one."""
import os

from image_dataset.checking import is_corrupted
from image_dataset.finding import find_jpg_files


def test_only_the_two_bad_files_are_corrupted(sample_tree):
    root, expected = sample_tree
    corrupted = [path for path in find_jpg_files(root) if is_corrupted(path)]
    assert len(corrupted) == expected["corrupted"]
    names = sorted(os.path.basename(path) for path in corrupted)
    assert names == ["not_an_image.jpg", "truncated.jpg"]
