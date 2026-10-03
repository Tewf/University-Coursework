"""A small hand-written logger: levels, console or file output, call logging.

The pieces, one per module: `levels` (the severity enumeration), `writing`
(how a line is formatted and where it goes), `calls` (the wrapper behind the
call-logging decorators), `logger` (the Logger class), `static_logger` (the same
features on a class that cannot be instantiated) and `singleton` (two ways to
allow only one Logger).
"""
