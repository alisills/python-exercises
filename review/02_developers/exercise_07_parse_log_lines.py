# Text processing
#
# Study: Splitting text
# https://docs.python.org/3.12/library/stdtypes.html#str.split
#
# From the project root: python grader.py 02 07
# Grading: parse(line) returns (timestamp, user, message). Raise ValueError for fewer than three fields.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement parse for a log line whose first two whitespace-separated fields are
#   the timestamp and username. Keep both as text.


# TODO 2 - Return those fields and the remaining message as a tuple. Preserve spaces inside
#   the message. Raise ValueError if any field is missing.


# TODO 3 - Check that "12:00 Jo hi  there" gives ("12:00", "Jo", "hi  there"). Verify that
#   "12:00 Jo" raises ValueError.


