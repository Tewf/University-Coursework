"""The whole command, run in-process with click's test runner."""
import json
import os

from click.testing import CliRunner
from PIL import Image

from main import main


def test_help_lists_the_two_size_options():
    result = CliRunner().invoke(main, ["--help"])
    assert result.exit_code == 0
    assert "Usage: main [OPTIONS] SOURCE_DIR TARGET_DIR" in result.output
    assert "-H, --height INTEGER" in result.output
    assert "-W, --width INTEGER" in result.output


def test_full_run_on_the_sample_tree(sample_tree, tmp_path):
    root, expected = sample_tree
    target = os.path.join(tmp_path, "dataset")
    result = CliRunner().invoke(main, [root, target, "-H", "32", "-W", "48"])
    assert result.exit_code == 0, result.output
    assert f"{expected['jpg_found']} .jpg found." in result.output
    assert f"Found {expected['duplicates']} duplicates." in result.output
    assert result.output.count("is corrupted, skipped.") == expected["corrupted"]

    with open(os.path.join(target, "mapping.json"), encoding="utf-8") as file:
        mapping = json.load(file)
    assert len(mapping) == expected["valid_unique"]
    for new_path in mapping.values():
        with Image.open(new_path) as image:
            assert image.size == (48, 32)


def test_refusing_to_reuse_a_full_target_aborts(sample_tree, tmp_path):
    root, _expected = sample_tree
    target = tmp_path / "dataset"
    target.mkdir()
    (target / "old.txt").write_text("x")
    result = CliRunner().invoke(main, [root, str(target)], input="n\n")
    assert result.exit_code == 1
    assert "Aborted" in result.output
    assert os.listdir(target) == ["old.txt"]
