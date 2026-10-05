"""StaticLogger: the Logger's features on the class itself, never on an instance."""
from own_logger.calls import log_each_call
from own_logger.levels import LogLevel
from own_logger.writing import format_line, write_line


class StaticLogger:
    """One logger shared by the whole program, used as StaticLogger.info(...).

    The state lives in class attributes, so every module that imports the class
    sees the same threshold and the same files. Creating an instance raises
    TypeError: an instance would add nothing, and would suggest it has its own state.
    """
    level = LogLevel.WARNING
    file_paths = []
    write_to_console = print

    def __init__(self):
        raise TypeError("StaticLogger cannot be instantiated; call its methods on the class.")

    @staticmethod
    def set_level(level):
        """Set the threshold. Raises TypeError if `level` is not a LogLevel."""
        if not isinstance(level, LogLevel):
            raise TypeError(f"expected a LogLevel, got {level!r}")
        StaticLogger.level = level

    @staticmethod
    def add_file(path):
        """Send messages to the file `path` too (and no longer to the console)."""
        StaticLogger.file_paths.append(path)

    @staticmethod
    def reset():
        """Put the threshold, files and console back to how they start."""
        StaticLogger.level = LogLevel.WARNING
        StaticLogger.file_paths = []
        StaticLogger.write_to_console = print

    @staticmethod
    def log(level, message):
        """Write `message` if `level` is at or above the threshold, else do nothing."""
        if not isinstance(level, LogLevel):
            raise TypeError(f"expected a LogLevel, got {level!r}")
        if level.value < StaticLogger.level.value:
            return
        write_line(format_line(level, message), StaticLogger.file_paths,
                   StaticLogger.write_to_console)

    @staticmethod
    def debug(message):
        """Log `message` at DEBUG."""
        StaticLogger.log(LogLevel.DEBUG, message)

    @staticmethod
    def info(message):
        """Log `message` at INFO."""
        StaticLogger.log(LogLevel.INFO, message)

    @staticmethod
    def warning(message):
        """Log `message` at WARNING."""
        StaticLogger.log(LogLevel.WARNING, message)

    @staticmethod
    def error(message):
        """Log `message` at ERROR."""
        StaticLogger.log(LogLevel.ERROR, message)

    @staticmethod
    def critical(message):
        """Log `message` at CRITICAL."""
        StaticLogger.log(LogLevel.CRITICAL, message)

    @staticmethod
    def log_calls(function):
        """Decorator: log each call of `function`, with its arguments, at DEBUG."""
        return log_each_call(function, StaticLogger.log, LogLevel.DEBUG)

    @staticmethod
    def log_calls_at(level):
        """Return a decorator like log_calls that logs at `level` instead."""
        def decorator(function):
            """Wrap `function` so each call is logged at `level` by StaticLogger."""
            return log_each_call(function, StaticLogger.log, level)
        return decorator
