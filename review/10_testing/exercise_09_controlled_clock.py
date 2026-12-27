# Clock control
#
# Study: Controlling callable results
# https://docs.python.org/3.12/library/unittest.mock.html#calling
#
# From the project root: python grader.py 10 09
# Grading: Test target(second, clock) for second 0 and zero-argument clocks returning 60 and 61 (True and False respectively). Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase test, create two zero-argument clock callables returning
#   the fixed integer seconds 60 and 61 respectively.


# TODO 2 - Call target with event second 0 and the first clock callable. Assert True at the
#   exact cutoff.


# TODO 3 - Call target with event second 0 and the second clock callable. Assert False one
#   second past the cutoff. Keep both checks independent of real time.


