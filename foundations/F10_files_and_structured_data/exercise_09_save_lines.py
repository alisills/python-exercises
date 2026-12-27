# F10 · 09 · Save lines
# A list of records needs a defined on-disk format. No rows means no line endings.
# Study: https://docs.python.org/3.12/tutorial/inputoutput.html
# From the project root: python grader.py F10 09
# Grading: Implement save_lines(path, rows). Use pathlib.Path arguments and UTF-8. Examples
#   use JSON notation (null means Python None).
# Example: source "old" with [["a","b"]] -> after "a\nb\n"
# Example: source "old" with [[]] -> after ""

# TODO 1 - Define save_lines(path, rows). Write only to the supplied path.


# TODO 2 - Replace the file with the supplied list of strings. End each row with a newline,
#   including the last one.


# TODO 3 - Write a local test using a temporary path for this case: source missing with
#   [["","Z"]] -> after "\nZ\n"


