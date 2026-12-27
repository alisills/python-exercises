# F09 · 17 · Parse rows
# A failure in one record need not discard valid records in the same batch.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 17
# Grading: Implement parse_rows(rows). Use the supplied arguments directly. Return values
#   instead of printing answers.
# Example: parse_rows(["1", "x", "0"]) -> [1, 0]
# Example: parse_rows([]) -> []

# TODO 1 - Define parse_rows(rows). Accept a list of strings containing valid and invalid
#   integer text.


# TODO 2 - Return valid integers in input order. Skip only conversion failures and keep zero.


# TODO 3 - Write an assertion under a main guard for this case. parse_rows(["", "-4"]) ->
#   [-4]


