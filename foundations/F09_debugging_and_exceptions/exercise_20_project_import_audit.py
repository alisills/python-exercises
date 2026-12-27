# F09 · 20 · Project import audit
# Project. Preserve useful data and record rejected entries without hiding unrelated
#   exceptions.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 20
# Grading: Implement audit(rows). Use the supplied arguments directly. Return values instead
#   of printing answers.
# Example: audit(["4", "bad", "-2", "0"]) -> {"values": [4, 0], "rejected": [2, 3]}
# Example: audit([]) -> {"values": [], "rejected": []}

# TODO 1 - Define audit(rows). Accept a list of text fields. A valid entry converts to a
#   nonnegative integer.


# TODO 2 - Return a dictionary with values for valid integers in order and rejected for the
#   one-based row numbers of malformed or negative entries.


# TODO 3 - Write an assertion under a main guard for this case. audit(["", "3"]) ->
#   {"values": [3], "rejected": [1]}


