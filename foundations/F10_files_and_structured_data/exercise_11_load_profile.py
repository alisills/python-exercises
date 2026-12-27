# F10 · 11 · Load profile
# A JSON object decodes to a dictionary. JSON numbers and strings retain different types.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 11
# Grading: Implement load_profile(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "{\"name\":\"Jo\",\"id\":7}" -> expected "Jo"
# Example: source "{}" -> expected null

# TODO 1 - Define load_profile(path). Read from the supplied path without changing it.


# TODO 2 - Read one valid JSON object. Return its name field or None if the key is absent.


# TODO 3 - Write a local test using a temporary path for this case: source "{\"name\":\"\"}"
#   -> expected ""


