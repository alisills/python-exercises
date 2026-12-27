# F10 · 16 · Csv total
# CSV fields arrive as strings. Convert a number before using it in a calculation.
# Study: https://docs.python.org/3.12/library/csv.html
# From the project root: python grader.py F10 16
# Grading: Implement csv_total(path). Use pathlib.Path arguments and UTF-8. Examples use JSON
#   notation (null means Python None).
# Example: source "item,units\na,2\nb,3\n" -> expected 5
# Example: source "item,units\n" -> expected 0

# TODO 1 - Define csv_total(path). Read from the supplied path without changing it.


# TODO 2 - Read a CSV with item and units headers. Return the sum of integer units. A header
#   alone gives zero.


# TODO 3 - Write a local test using a temporary path for this case: source
#   "item,units\n\"tea, green\",4\n" -> expected 4


