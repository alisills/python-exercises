# F09 · 14 · Field status
# Distinct handlers can preserve the reason a field could not be processed.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 14
# Grading: Implement field_status(record). Use the supplied arguments directly. Return values
#   instead of printing answers.
# Example: field_status({}) -> "missing"
# Example: field_status({"count": "x"}) -> "invalid"

# TODO 1 - Define field_status(record). Accept a dictionary. Try reading its count key and
#   converting the text to an integer.


# TODO 2 - Return "missing" on KeyError, "invalid" on ValueError and "ok" after a valid
#   conversion.


# TODO 3 - Write an assertion under a main guard for this case. field_status({"count": "0"})
#   -> "ok"


