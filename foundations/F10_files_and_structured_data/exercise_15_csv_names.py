# F10 · 15 · Csv names
# CSV allows commas inside quoted fields. Use the standard csv module to respect quoting and
#   a header.
# Study: https://docs.python.org/3.12/library/csv.html
# From the project root: python grader.py F10 15
# Grading: Implement csv_names(path). Use pathlib.Path arguments and UTF-8. Examples use JSON
#   notation (null means Python None).
# Example: source "name,team\n\"Lee, Jo\",A\nBo,B\n" -> expected ["Lee, Jo","Bo"]
# Example: source "name,team\n" -> expected []

# TODO 1 - Define csv_names(path). Read from the supplied path without changing it.


# TODO 2 - Read a CSV file with name and team headers. Return every name in file order. An
#   empty file gives an empty list.


# TODO 3 - Write a local test using a temporary path for this case: source "" -> expected []


