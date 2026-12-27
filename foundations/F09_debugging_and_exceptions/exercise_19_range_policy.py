# F09 · 19 · Range policy
# A reversed interval is a configuration error. An out-of-range value is a normal comparison
#   result.
# Study: https://docs.python.org/3.12/tutorial/errors.html
# From the project root: python grader.py F09 19
# Grading: Implement range_policy(low, high, value). Use the supplied arguments directly.
#   Return values instead of printing answers.
# Example: range_policy(2, 5, 2) -> True
# Example: range_policy(1, 1, 2) -> False

# TODO 1 - Define range_policy(low, high, value). Accept integer endpoints and a test value.


# TODO 2 - Raise ValueError if low exceeds high. Otherwise return a Boolean for membership
#   including both ends.


# TODO 3 - Write a local test under a main guard that catches the expected exception.
#   range_policy(5, 2, 3) -> raises ValueError


