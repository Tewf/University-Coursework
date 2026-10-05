"""The wrapper that logs each call of a function, shared by both logger classes."""
import functools


def log_each_call(function, log, level):
    """Return a function that behaves like `function` and logs every call first.

    Input: `function`, any callable; `log`, a function taking (level, message),
    such as Logger.log; `level`, the LogLevel the calls are logged at.
    Output: the wrapper. Calling it logs "call NAME(args=..., kwargs=...)" and
    then returns whatever `function` returns, or lets its exception through.
    """
    # functools.wraps copies the name and docstring of `function` onto the
    # wrapper, so the log, help() and error messages still show the real name.
    @functools.wraps(function)
    def wrapper(*args, **kwargs):
        """Log the call, then run `function` with the same arguments."""
        log(level, f"call {function.__name__}(args={args!r}, kwargs={kwargs!r})")
        return function(*args, **kwargs)
    return wrapper
