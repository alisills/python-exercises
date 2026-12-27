# F10 · 06 · Read optional
# A missing file raises FileNotFoundError. An empty file exists and contains empty text.
# Study: https://docs.python.org/3.12/library/pathlib.html
# From the project root: python grader.py F10 06
# Grading: Implement read_optional(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source missing -> expected null
# Example: source "" -> expected ""

# TODO 1 - Define read_optional(path). Read from the supplied path without changing it.


# TODO 2 - Return the full file text when present and None for a missing path. Handle only
#   FileNotFoundError.


# TODO 3 - Write a local test using a temporary path for this case: source "Z\n" -> expected
#   "Z\n"


