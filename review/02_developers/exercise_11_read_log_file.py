# File reading
#
# Study: Text files and encodings
# https://docs.python.org/3.12/tutorial/inputoutput.html#reading-and-writing-files
#
# From the project root: python grader.py 02 11
# Grading: read_log(path) returns list of UTF-8 lines without newlines. Propagate FileNotFoundError.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement read_log for a pathlib.Path. Open the supplied file as UTF-8 and read
#   messages in file order.


# TODO 2 - Return one string per line without line endings. Return [] for an empty file and
#   allow FileNotFoundError to reach the caller for a missing file.


# TODO 3 - Create a temporary file with Zoë and B on separate lines. Assert the result is
#   ["Zoë", "B"]. Check empty and missing paths separately.


