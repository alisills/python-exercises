# Binary search
# Looking at the middle of a sorted range lets you discard half the remaining candidates.
#   O(log n) grows by about one step when the input doubles.
# Study: https://docs.python.org/3.12/library/bisect.html
# From the project root: python grader.py 05 07
# Grading: Implement locate(ids, target). Keep the inputs unchanged.

# TODO 1 - Search an ascending list of distinct integers by repeatedly halving the search
#   range. Avoid a linear scan.


# TODO 2 - Return the zero-based index of the exact target or -1 if absent.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   locate([2,6,9,14],9) -> 2
#   locate([2,6],4) -> -1


