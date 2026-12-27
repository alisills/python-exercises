# Test doubles
#
# Study: Recording calls
# https://docs.python.org/3.12/library/unittest.mock.html#unittest.mock.Mock
#
# From the project root: python grader.py 10 08
# Grading: Test target(message, send) with "failed password" (send the message once) and "ok" (no call). Supply a recording callable. Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase test, create a recording callable that accepts one
#   message and stores every delivery in a list.


# TODO 2 - Pass "failed password" and the recorder to target. Assert the complete list is
#   ["failed password"] so duplicate deliveries fail the test.


# TODO 3 - Use a fresh recorder with "ok". Assert that the delivery list stays empty.


