# Exceptions
#
# Study: Exception chaining
# https://docs.python.org/3.12/tutorial/errors.html#exception-chaining
#
# From the project root: python grader.py 02 10
# Grading: parse_limit(text) returns int. Define MalformedLimit(ValueError) chained from ValueError and OutOfRange(ValueError).
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Define MalformedLimit and OutOfRange as separate ValueError subclasses.
#   Implement parse_limit for text representing an integer.


# TODO 2 - Return integers 1 through 5 inclusive. Raise MalformedLimit for invalid text
#   with the conversion error as its cause. Raise OutOfRange for other integers.


# TODO 3 - Verify that "1" and "5" succeed, "0" and "6" raise OutOfRange, and blank text
#   raises MalformedLimit with a ValueError cause.


