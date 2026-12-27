# F09 · 16 · Strict amount
# Exception chaining retains the cause behind a higher-level error. Use raise from when
#   translating exceptions.
# Study: https://docs.python.org/3.12/tutorial/errors.html#exception-chaining
# From the project root: python grader.py F09 16
# Grading: Implement strict_amount(text). Use the supplied arguments directly. Return values
#   instead of printing answers.
# Example: strict_amount("9") -> 9
# Example: strict_amount("") -> raises ValueError

# TODO 1 - Define strict_amount(text). Accept a string and try to convert it to an integer.


# TODO 2 - Return the integer on success. On conversion failure raise a new ValueError with
#   the original ValueError as its explicit cause.


# TODO 3 - Write a local test under a main guard that catches the expected exception.
#   strict_amount("NaN") -> raises ValueError


