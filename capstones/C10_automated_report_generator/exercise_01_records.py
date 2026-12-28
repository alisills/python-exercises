# C10 | Milestone 1 | records
# Read individual measurements from incoming harvest logs.
# Study: https://docs.python.org/3.12/library/itertools.html
# From the project root: python grader.py C10 01
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: records(lines). Yield records lazily from a single-pass iterator of lines. Skip blank
#   lines and strip both fields. Convert weight to int.
# Example arguments [[" Z , 2 ","","A,3","Z,5"]] -> yielded items [["Z",2],["A",3],["Z",5]]

# TODO 1 - Implement records(lines) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
