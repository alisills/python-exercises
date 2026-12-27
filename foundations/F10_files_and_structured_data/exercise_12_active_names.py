# F10 · 12 · Active names
# An array of JSON objects becomes a list of dictionaries. A JSON Boolean becomes a Python
#   Boolean.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 12
# Grading: Implement active_names(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "[{\"name\":\"A\",\"active\":true},{\"name\":\"B\",\"active\":false}]" ->
#   expected ["A"]
# Example: source "[]" -> expected []

# TODO 1 - Define active_names(path). Read from the supplied path without changing it.


# TODO 2 - Return names in file order from records whose active field is true. Missing active
#   means inactive. All records have a name.


# TODO 3 - Write a local test using a temporary path for this case: source
#   "[{\"name\":\"Jo\"}]" -> expected []


