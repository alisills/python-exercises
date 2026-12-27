# Log pipeline
#
# Study: Lazy transformations
# https://docs.python.org/3.12/tutorial/classes.html#generator-expressions
#
# From the project root: python grader.py 09 10
# Grading: sources(lines) returns lazy iterator of matching sources from "source message" lines, retaining repeats.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement sources for an iterator of lines containing a source token, a space
#   and a message. Check the message for "failed password" anywhere, ignoring case.


# TODO 2 - Return an iterator that produces the source of each matching line as needed.
#   Preserve repeats and stop reading as soon as each result is available.


# TODO 3 - Check that ["A ok", "B FAILED PASSWORD", "B failed password"] produces "B"
#   twice. Request only the first result and verify the final line remains unread.


