# Early stopping
#
# Study: Requesting the next item
# https://docs.python.org/3.12/library/functions.html#next
#
# From the project root: python grader.py 09 07
# Grading: first_failure(messages) returns original matching line or None. Stop at first match.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement first_failure for a single-pass sequence of messages. Find the first
#   message containing "failed password" anywhere, ignoring case.


# TODO 2 - Return the original matching string immediately without reading another message.
#   Return None if no message matches.


# TODO 3 - Verify that ["ok", "Failed Password", "later"] returns "Failed Password". Check
#   that "later" remains available on the same iterator. Check an empty iterator gives
#   None.


