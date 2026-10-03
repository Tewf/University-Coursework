"""Format one log line and send it to the files or to the console."""
from datetime import datetime


def format_line(level, message):
    """Return the text of one log line, e.g. "2026-10-03 14:02:11 WARNING: disk full".

    Input: a LogLevel and the message (any object, converted with str).
    Output: a str without a trailing newline.
    """
    time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    return f"{time} {level.name}: {message}"


def write_line(line, file_paths, write_to_console):
    """Append `line` to every file of `file_paths`, or to the console if there are none.

    Input: the line (str); a list of file paths; a function that prints one str.
    Output: None. Each file is opened in append mode and closed again, so the
    line is on disk when this returns, and a missing file is created (its
    folder must exist, otherwise OSError is raised).
    """
    if len(file_paths) == 0:
        write_to_console(line)
        return
    for path in file_paths:
        with open(path, "a", encoding="utf-8") as file:
            file.write(line + "\n")
