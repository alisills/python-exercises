# Service boundaries
#
# Study: Methods as callable values
# https://docs.python.org/3.12/tutorial/classes.html#method-objects
#
# From the project root: python grader.py 03 09
# Grading: Service(reader).count() calls zero-argument reader for messages. Propagate file errors.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement Service with a reader callable that takes no arguments and supplies a
#   collection of message strings.


# TODO 2 - Make count() obtain the messages and return how many contain "failed password"
#   anywhere, ignoring case. Let file errors propagate.


# TODO 3 - Supply a reader returning ["FAILED PASSWORD", "Accepted password"] and assert a
#   count of 1. Verify that a reader raising FileNotFoundError passes that error to the
#   caller.


