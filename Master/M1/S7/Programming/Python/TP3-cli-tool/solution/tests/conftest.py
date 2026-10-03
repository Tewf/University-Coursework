"""Shared fixture: a fresh sample tree in pytest's temporary directory."""
import os

import pytest

from sample_tree import build_sample_tree


@pytest.fixture
def sample_tree(tmp_path):
    """Return (root, expected) for a sample tree built under tmp_path."""
    root = os.path.join(tmp_path, "images")
    expected = build_sample_tree(root)
    return root, expected
