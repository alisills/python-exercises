# F09 · 09 · Get field
# A missing key raises KeyError. A stored empty string is still a real value.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 09
# Grading: Implement get_field(record, key). Use the supplied arguments directly. Return
#   values instead of printing answers.
# Example: get_field({"a": "x"}, "a") -> "x"
# Example: get_field({}, "a") -> "missing"

# TODO 1 - Define get_field(record, key). Accept a dictionary and a string key. Use a try
#   block to read the key.


# TODO 2 - Catch KeyError and return "missing" only if that key is absent.


# TODO 3 - Write an assertion under a main guard for this case. get_field({"a": ""}, "a") ->
#   ""


