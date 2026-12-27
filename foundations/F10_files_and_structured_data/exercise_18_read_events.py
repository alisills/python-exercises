# F10 · 18 · Read events
# In newline-delimited JSON, each nonblank line is a separate document.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 18
# Grading: Implement read_events(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "{\"a\":1}\n\n{\"b\":2}\n" -> expected [{"a":1},{"b":2}]
# Example: source "" -> expected []

# TODO 1 - Define read_events(path). Read from the supplied path without changing it.


# TODO 2 - Read a UTF-8 file with one JSON object per nonblank line. Return all decoded
#   objects in order. Raise ValueError for a malformed line or non-object.


# TODO 3 - Write a local test using a temporary path for this case: source "oops" -> raises
#   ValueError


