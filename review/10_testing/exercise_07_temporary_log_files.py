# Temporary files
#
# Study: Temporary directories
# https://docs.python.org/3.12/library/tempfile.html#tempfile.TemporaryDirectory
#
# From the project root: python grader.py 10 07
# Grading: Test target(path) with pathlib paths for missing (FileNotFoundError), empty ([]) and UTF-8 file containing Zoë on one line (["Zoë"]). Use TemporaryDirectory. Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase test, create a TemporaryDirectory and a pathlib.Path
#   inside it. Assert that calling target on the missing path raises FileNotFoundError.


# TODO 2 - Create an empty file at that path. Assert that target returns an empty list.


# TODO 3 - Write a single UTF-8 line containing "Zoë" to the same file. Assert that target
#   returns ["Zoë"]. Keep all checks inside the temporary directory's lifetime.


