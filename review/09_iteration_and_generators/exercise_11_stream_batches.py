# Project – batch a stream
#
# Study: https://docs.python.org/3.12/tutorial/classes.html#generators
# From the project root: python grader.py 09 11
# Grading: Implement batches(items, size) as a generator for a single-pass input and a
#   positive batch size.

# TODO 1 - Yield lists containing up to size items, preserving order. Produce each full
#   batch before reading more input.


# TODO 2 - Yield a final short list only when there are items left. Empty input should yield
#   nothing.


# TODO 3 - Check [1, 2, 3] and size 2 for [[1, 2], [3]]. Read one batch from a longer
#   iterator and verify the next item is still available.


