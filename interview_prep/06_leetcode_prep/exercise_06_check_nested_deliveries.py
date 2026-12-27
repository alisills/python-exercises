# 06 · Check nested deliveries — Stacks
# The most recent unfinished package must be closed before an outer package can close.
# Study: https://docs.python.org/3.12/tutorial/datastructures.html#using-lists-as-stacks
# Review: ../05_algorithms/exercise_06_stack_depth.py
# From the project root: python grader.py 06 06
# Grading: Implement packing_error(actions). Return the result without modifying the inputs.

# TODO 1 - Read actions such as "+A" to open package A and "-A" to close it. Each action is a
#   sign and a case-sensitive one-letter ID. Return the zero-based position of the first
#   wrong or unmatched close.


# TODO 2 - If the input ends with open packages, return the number of actions. Return -1 only
#   when all packages closed in the correct order.
#   packing_error(["+A","+B","-A","-B"]) -> 2
#   packing_error(["+A","+B","-B","-A"]) -> -1


# TODO 3 - Check a close without an open for error 0. Check a single unclosed package for
#   error 1. Verify an empty sequence gives -1.


# Next challenge: Valid Parentheses
# https://leetcode.com/problems/valid-parentheses/
# Translate opening and closing package IDs into paired symbols. The website asks only
#   whether the entire sequence is valid.
