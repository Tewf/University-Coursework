"""Question 6 and the names of question 7."""
import os

import pytest

from image_dataset.target import ensure_target_directory, image_name


def refuse(_message):
    raise AssertionError("the user should not have been asked")


def test_missing_directory_is_created_without_asking(tmp_path):
    target = os.path.join(tmp_path, "out", "nested")
    assert ensure_target_directory(target, refuse)
    assert os.path.isdir(target)


def test_empty_directory_needs_no_confirmation(tmp_path):
    assert ensure_target_directory(str(tmp_path), refuse)


def test_non_empty_directory_asks_and_obeys(tmp_path):
    (tmp_path / "old.jpg").write_bytes(b"x")
    messages = []

    def answer_no(message):
        messages.append(message)
        return False

    assert not ensure_target_directory(str(tmp_path), answer_no)
    assert len(messages) == 1 and "not empty" in messages[0]
    assert ensure_target_directory(str(tmp_path), lambda message: True)


def test_a_file_is_not_a_target(tmp_path):
    path = tmp_path / "file.txt"
    path.write_text("x")
    with pytest.raises(NotADirectoryError):
        ensure_target_directory(str(path), refuse)


def test_image_names_are_zero_padded():
    assert image_name(1) == "image_00001.jpg"
    assert image_name(42) == "image_00042.jpg"
    assert image_name(7, digits=3) == "image_007.jpg"
