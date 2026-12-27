# I04 · 09 · Stateful closures
# Successive calls to one closure can share private state. Separate closures should start
#   fresh.
# Study: https://docs.python.org/3.12/tutorial/controlflow.html
# From the project root: python grader.py I04 09
# Grading: Use the exact names below. Keep interactive calls under a main guard.

# TODO 1 - Define sequence(start) returning a zero-argument callable.


# TODO 2 - Return start on the first call and advance by one on each subsequent call.


# Self-check: Interleave two sequences beginning at 3 and 8. Expect 3, 8, 4 and 9.
