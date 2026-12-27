# Protocols
#
# Study: Structural typing
# https://docs.python.org/3.12/library/typing.html#typing.Protocol
#
# From the project root: python grader.py 07 09
# Grading: Reader Protocol with read() returning list[str]. Annotate count(reader) with Reader and int. Count failed passwords.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Define Reader as a Protocol with a read() method returning list[str]. Annotate
#   count with a Reader parameter and an int result.


# TODO 2 - Implement count to read messages and count lines containing "failed password"
#   anywhere, ignoring case.


# TODO 3 - Create an in-memory reader with two matching messages and one success. Assert a
#   result of 2. Verify that a reader returning [] gives 0.


