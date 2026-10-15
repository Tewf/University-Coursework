"""Imported first by every section: what the explained notebook set up once, now a module."""

import os
import sys
from pathlib import Path

from IPython.display import Code, display

SOLUTION = Path.cwd().parent / "solution"
# The shell commands below must use this notebook's interpreter and its packages,
# whatever shell started the kernel: its bin/ goes first on the PATH.
os.environ["PATH"] = str(Path(sys.executable).parent) + os.pathsep + os.environ["PATH"]


def show(name, language):
    "Display a file of ../solution/ with syntax highlighting."
    display(Code(filename=str(SOLUTION / name), language=language))


def show_beside(name, language):
    "Display a file of this book's own folder: a check kept here, not handed in."
    display(Code(filename=str(Path.cwd() / name), language=language))
