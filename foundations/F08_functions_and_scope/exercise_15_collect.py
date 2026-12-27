# F08 · 15 · Collect
# A mutable default can accidentally retain earlier changes. None can represent an omitted
#   list.
# Study: https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions
# From the project root: python grader.py F08 15
# Grading: Implement collect(item, existing=None). Use the supplied arguments directly.
#   Return values instead of printing answers.
# Example: collect("a") -> ["a"]
# Example: collect("b", ["x"]) -> ["x", "b"]

# TODO 1 - Define collect(item, existing=None). Accept a string and an optional list of
#   strings.


# TODO 2 - Return a new list with the item at the end. Start from an empty list when omitted.
#   Verify two consecutive calls are independent.


# TODO 3 - Write an assertion under a main guard for this case. collect("c") -> ["c"]


