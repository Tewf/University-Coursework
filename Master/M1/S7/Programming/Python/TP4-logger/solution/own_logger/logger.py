"""The Logger class: a threshold, the five level methods, and file output."""
from own_logger.calls import log_each_call
from own_logger.levels import LogLevel
from own_logger.writing import format_line, write_line


class Logger:
    """Writes messages at or above a severity threshold, to files or to the console.

    Attributes:
        level: the LogLevel below which messages are dropped (WARNING at first,
            as in Python's logging module).
        file_paths: the files every kept message is appended to; while it is
            empty, messages go to the console instead.
        write_to_console: the function that prints a line (print by default;
            a program with a progress bar passes tqdm.write).
    """

    def __init__(self, level=LogLevel.WARNING, write_to_console=print):
        self.level = level
        self.file_paths = []
        self.write_to_console = write_to_console

    def set_level(self, level):
        """Set the threshold. Raises TypeError if `level` is not a LogLevel."""
        if not isinstance(level, LogLevel):
            raise TypeError(f"expected a LogLevel, got {level!r}")
        self.level = level

    def add_file(self, path):
        """Send messages to the file `path` too (and no longer to the console)."""
        self.file_paths.append(path)

    def log(self, level, message):
        """Write `message` if `level` is at or above the threshold, else do nothing.

        Input: a LogLevel and a message. Output: None.
        Raises TypeError if `level` is not a LogLevel.
        """
        if not isinstance(level, LogLevel):
            raise TypeError(f"expected a LogLevel, got {level!r}")
        if level.value < self.level.value:
            return
        write_line(format_line(level, message), self.file_paths, self.write_to_console)

    def debug(self, message):
        """Log `message` at DEBUG."""
        self.log(LogLevel.DEBUG, message)

    def info(self, message):
        """Log `message` at INFO."""
        self.log(LogLevel.INFO, message)

    def warning(self, message):
        """Log `message` at WARNING."""
        self.log(LogLevel.WARNING, message)

    def error(self, message):
        """Log `message` at ERROR."""
        self.log(LogLevel.ERROR, message)

    def critical(self, message):
        """Log `message` at CRITICAL."""
        self.log(LogLevel.CRITICAL, message)

    def log_calls(self, function):
        """Decorator: log each call of `function`, with its arguments, at DEBUG.

        Use it as `@logger.log_calls` above a definition, or as
        `logger.log_calls(function)` on a function that already exists.
        """
        return log_each_call(function, self.log, LogLevel.DEBUG)

    def log_calls_at(self, level):
        """Return a decorator like log_calls that logs at `level` instead.

        Use it as `@logger.log_calls_at(LogLevel.INFO)`: the call with the
        level runs first and gives back the decorator that is then applied.
        """
        def decorator(function):
            """Wrap `function` so each call is logged at `level` by this logger."""
            return log_each_call(function, self.log, level)
        return decorator
