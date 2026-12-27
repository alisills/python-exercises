# F09 · 12 · Validate name
# A validator can distinguish malformed input from missing data.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 12
# Grading: Implement validate_name(value). Use the supplied arguments directly. Return values
#   instead of printing answers.
# Example: validate_name(" Jo ") -> "Jo"
# Example: validate_name(None) -> raises TypeError

# TODO 1 - Define validate_name(value). Accept a value that should be a nonblank name.


# TODO 2 - Raise TypeError for nonstrings and ValueError for whitespace-only strings. Return
#   the trimmed name otherwise.


# TODO 3 - Write a local test under a main guard that catches the expected exception.
#   validate_name("  ") -> raises ValueError


