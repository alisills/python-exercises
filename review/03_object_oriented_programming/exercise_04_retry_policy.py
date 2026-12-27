# Validation
#
# Study: Custom exceptions
# https://docs.python.org/3.12/tutorial/errors.html#user-defined-exceptions
#
# From the project root: python grader.py 03 04
# Grading: RetryPolicy(limit) exposes limit. Define InvalidLimit(ValueError).
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Define InvalidLimit as a subclass of ValueError. Create RetryPolicy with an
#   integer limit.


# TODO 2 - Store a positive limit on the instance. Raise InvalidLimit during construction
#   for zero or negative limits.


# TODO 3 - Assert that a policy created with 1 exposes limit 1. Check that 0 and -1 each
#   raise InvalidLimit.


