"""Questions 3 to 6, 8 and 9: the Logger class."""
import pytest

from own_logger.levels import LogLevel
from own_logger.logger import Logger


def make_logger(level=LogLevel.DEBUG):
    """A Logger that collects console lines in a list instead of printing."""
    lines = []
    return Logger(level, write_to_console=lines.append), lines


def test_levels_have_the_standard_numbers():
    assert [level.value for level in LogLevel] == [10, 20, 30, 40, 50]


def test_default_threshold_is_warning(capsys):
    logger = Logger()
    logger.info("hidden")
    logger.warning("shown")
    output = capsys.readouterr().out
    assert "hidden" not in output
    assert output.strip().endswith("WARNING: shown")


def test_messages_below_the_threshold_are_dropped():
    logger, lines = make_logger(LogLevel.ERROR)
    logger.debug("d")
    logger.info("i")
    logger.warning("w")
    logger.error("e")
    logger.critical("c")
    assert [line.split(" ", 2)[2] for line in lines] == ["ERROR: e", "CRITICAL: c"]


def test_set_level_changes_the_threshold_and_checks_its_type():
    logger, lines = make_logger(LogLevel.ERROR)
    logger.set_level(LogLevel.DEBUG)
    logger.debug("now visible")
    assert len(lines) == 1
    with pytest.raises(TypeError):
        logger.set_level(20)
    with pytest.raises(TypeError):
        logger.log(20, "an int is not a level")


def test_files_replace_the_console(tmp_path):
    logger, lines = make_logger()
    first = tmp_path / "a.log"
    second = tmp_path / "b.log"
    logger.add_file(str(first))
    logger.add_file(str(second))
    logger.info("one")
    logger.error("two")
    assert lines == []
    for path in (first, second):
        content = path.read_text().splitlines()
        assert len(content) == 2
        assert content[0].endswith("INFO: one")
        assert content[1].endswith("ERROR: two")


def test_log_calls_logs_name_and_arguments_and_keeps_the_result():
    logger, lines = make_logger()

    @logger.log_calls
    def add(left, right=0):
        """Return left + right."""
        return left + right

    assert add(2, right=3) == 5
    assert add.__name__ == "add"
    assert lines[0].endswith("DEBUG: call add(args=(2,), kwargs={'right': 3})")


def test_log_calls_at_uses_the_given_level():
    logger, lines = make_logger(LogLevel.INFO)

    @logger.log_calls_at(LogLevel.INFO)
    def shown():
        return "s"

    @logger.log_calls
    def hidden():
        return "h"

    assert shown() == "s" and hidden() == "h"
    assert len(lines) == 1 and "INFO: call shown" in lines[0]
