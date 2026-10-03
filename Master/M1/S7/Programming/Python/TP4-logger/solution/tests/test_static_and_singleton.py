"""Questions 10 and 11: StaticLogger and the two singletons."""
import pytest

from own_logger import singleton
from own_logger.levels import LogLevel
from own_logger.logger import Logger
from own_logger.static_logger import StaticLogger


@pytest.fixture(autouse=True)
def fresh_state():
    """Every test starts with no singleton built and a default StaticLogger."""
    singleton._instances.clear()
    singleton.SingletonLogger._instance = None
    StaticLogger.reset()
    yield
    StaticLogger.reset()


def test_static_logger_cannot_be_instantiated():
    with pytest.raises(TypeError):
        StaticLogger()


def test_static_logger_works_on_the_class(tmp_path):
    lines = []
    StaticLogger.write_to_console = lines.append
    StaticLogger.set_level(LogLevel.INFO)
    StaticLogger.debug("hidden")
    StaticLogger.info("shown")
    assert len(lines) == 1 and lines[0].endswith("INFO: shown")

    path = tmp_path / "static.log"
    StaticLogger.add_file(str(path))
    double = StaticLogger.log_calls_at(LogLevel.WARNING)(lambda x: 2 * x)
    assert double(4) == 8
    assert "WARNING: call <lambda>(args=(4,)" in path.read_text()


def test_decorated_logger_is_built_once(capsys):
    first = singleton.DecoratedLogger(LogLevel.DEBUG)
    second = singleton.DecoratedLogger(LogLevel.CRITICAL)
    assert first is second
    assert first.level == LogLevel.DEBUG
    assert isinstance(first, Logger)
    assert capsys.readouterr().out.count("constructor called") == 1


def test_singleton_logger_is_built_once_and_keeps_its_files(capsys, tmp_path):
    first = singleton.SingletonLogger(LogLevel.DEBUG)
    first.add_file(str(tmp_path / "x.log"))
    second = singleton.SingletonLogger(LogLevel.CRITICAL)
    assert first is second
    assert second.level == LogLevel.DEBUG
    assert len(second.file_paths) == 1
    assert capsys.readouterr().out.count("creating the only instance") == 1
