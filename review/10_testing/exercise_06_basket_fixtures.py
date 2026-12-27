# Fixtures
#
# Study: Per-test fixtures
# https://docs.python.org/3.12/library/unittest.html#unittest.TestCase.setUp
#
# From the project root: python grader.py 10 06
# Grading: Use setUp to create a fresh basket via target() with items list and add(item). Test empty and adding "a" in separate tests. Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase subclass, implement setUp to call target() before every
#   test and store the new basket on the test instance.


# TODO 2 - Write a test method asserting that the new basket's items list is empty.


# TODO 3 - Write a second test method that adds "a" once and asserts the items list is
#   exactly ["a"]. Use the basket created by setUp.


