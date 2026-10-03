"""Questions 1, 2, 7 and 8: the TP3 command, logged."""
import os

from click.testing import CliRunner

from organise_images_logged import main
from sample_tree import build_sample_tree


def run(tmp_path, extra_options):
    source = os.path.join(tmp_path, "images")
    expected = build_sample_tree(source)
    log_file = os.path.join(tmp_path, "run.log")
    arguments = [source, os.path.join(tmp_path, "dataset"), "--log-file", log_file]
    result = CliRunner().invoke(main, arguments + extra_options)
    assert result.exit_code == 0, result.output
    with open(log_file, encoding="utf-8") as file:
        return file.read(), expected


def test_standard_logging_to_a_file(tmp_path):
    log, expected = run(tmp_path, ["--log-level", "INFO"])
    assert f"INFO organise_images: {expected['jpg_found']} .jpg found." in log
    assert log.count("ERROR organise_images:") == expected["corrupted"]
    assert "DEBUG" not in log


def test_own_logger_logs_calls_at_debug(tmp_path):
    log, expected = run(tmp_path, ["--own-logger", "--log-level", "DEBUG"])
    assert "DEBUG: call find_jpg_files(" in log
    assert log.count("INFO: call copy_and_resize(") == expected["valid_unique"]
    assert log.count("ERROR:") == expected["corrupted"]
