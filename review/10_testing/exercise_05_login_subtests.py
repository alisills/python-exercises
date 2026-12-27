# Table driven tests
#
# Study: Subtests
# https://docs.python.org/3.12/library/unittest.html#distinguishing-test-iterations-using-subtests
#
# From the project root: python grader.py 10 05
# Grading: Use subTest for target(message) with "failed password", "FAILED PASSWORD", "Failed Password", "ok" (only last False). Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase test method, prepare four cases. Expect True for "failed
#   password", "FAILED PASSWORD" and "Failed Password", and False for "ok".


# TODO 2 - Run each case in a subTest labeled with the input message. Use only the four
#   specified strings.


# TODO 3 - Inside each subtest, call target with the message and assert the exact expected
#   Boolean.


# Self-check: The grader should confirm that your tests detect all four faults.


