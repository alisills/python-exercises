# F10 · 17 · Group sales
# A running total per group can span nonadjacent rows.
# Study: https://docs.python.org/3.12/library/csv.html
# From the project root: python grader.py F10 17
# Grading: Implement group_sales(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "team,units\nA,2\nB,1\nA,4\n" -> expected {"A":6,"B":1}
# Example: source "team,units\n" -> expected {}

# TODO 1 - Define group_sales(path). Read from the supplied path without changing it.


# TODO 2 - Read CSV with team and units headers. Return a dictionary of total integer units
#   for each team.


# TODO 3 - Write a local test using a temporary path for this case: source
#   "team,units\nX,0\n" -> expected {"X":0}


