"""The five severity levels, with the same numbers as Python's logging module."""
from enum import Enum


class LogLevel(Enum):
    """A message's severity. Comparing two levels means comparing their `.value`."""
    DEBUG = 10
    INFO = 20
    WARNING = 30
    ERROR = 40
    CRITICAL = 50
