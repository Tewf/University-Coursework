"""Reading the OPL `.dat` instances, for the scripts that check each OPL model.

One reader shared by every check_*.py that loads a .dat file, so a fix to the
format lands in one place. Each script reaches it with one sys.path line
pointing at this folder.
"""

import ast
import re
from pathlib import Path


def read_dat(path):
    """Read a simple OPL .dat file of `name = value;` lines into a dict.

    Handles numbers and (nested) arrays written with commas, with spaces only,
    or with a mix of both; `//` comments are dropped. Values keep the type they
    are written with: `3` is an int, `3.0` a float. Not a full OPL data reader:
    no sets, tuples or ranges.
    """
    text = re.sub(r"//[^\n]*", "", Path(path).read_text())
    data = {}
    for statement in text.split(";"):
        if "=" not in statement:
            continue
        name, value = (part.strip() for part in statement.split("=", 1))
        value = re.sub(r"(?<=[\d\]])\s+(?=[-\d\[])", ",", value)  # spaces between items become commas
        data[name] = ast.literal_eval(value)
    return data
