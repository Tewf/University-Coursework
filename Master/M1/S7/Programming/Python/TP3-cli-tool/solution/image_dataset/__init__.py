"""Tools to turn a messy folder of .jpg files into a clean image dataset.

Each module does one job: finding files and their duplicates, checking that an
image opens, preparing the target directory, resizing, and writing the record
of what was renamed to what. None of them prints anything; the command line in
`main.py` decides what the user sees.
"""
