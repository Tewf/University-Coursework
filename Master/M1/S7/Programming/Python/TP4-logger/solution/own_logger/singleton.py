"""Two ways to make sure only one Logger ever exists.

1. A class decorator, `singleton`, that keeps the instances in a dictionary.
2. A class, `SingletonLogger`, that keeps its instance in a class attribute and
   hands it back from __new__, the method that really creates the object.
Both constructors print a line, so a run shows how many times each one ran.
"""
from own_logger.logger import Logger

# One instance per decorated class, filled the first time the class is called.
_instances = {}


def singleton(cls):
    """Class decorator: calling the class returns the same instance every time.

    Input: a class. Output: a function that builds the instance on its first
    call and returns the stored one on every later call; the arguments of later
    calls are ignored. The decorated name is then this function, not the class,
    so isinstance(x, DecoratedName) no longer works.
    """
    def get_instance(*args, **kwargs):
        """Build the one instance on the first call, and return it ever after."""
        if cls not in _instances:
            _instances[cls] = cls(*args, **kwargs)
        return _instances[cls]
    return get_instance


@singleton
class DecoratedLogger(Logger):
    """A Logger made single by the `singleton` decorator."""

    def __init__(self, *args, **kwargs):
        print("DecoratedLogger: constructor called")
        super().__init__(*args, **kwargs)


class SingletonLogger(Logger):
    """A Logger whose every construction returns the one same object.

    The arguments of the first construction set it up; later ones are ignored.
    """
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            print("SingletonLogger: creating the only instance")
            cls._instance = super().__new__(cls)
            cls._instance.initialised = False
        return cls._instance

    def __init__(self, *args, **kwargs):
        # Python calls __init__ after every __new__, even when __new__ returned
        # the existing object. Without this check, a second SingletonLogger()
        # would run Logger.__init__ again and silently empty file_paths.
        if self.initialised:
            return
        super().__init__(*args, **kwargs)
        self.initialised = True
