# F10 · 13 · Load settings
# Invalid JSON syntax differs from a valid JSON value with the wrong shape.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 13
# Grading: Implement load_settings(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "{\"n\":2}" -> expected {"n":2}
# Example: source "[1]" -> raises ValueError

# TODO 1 - Define load_settings(path). Read from the supplied path without changing it.


# TODO 2 - Return a decoded dictionary. Raise ValueError for malformed JSON or any top-level
#   value other than an object.


# TODO 3 - Write a local test using a temporary path for this case: source "{" -> raises
#   ValueError


