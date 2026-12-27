# 23 · Shared print blocks — Math and strings
# A common factor of two lengths gives a possible block size. Text must also repeat exactly.
# Study: https://cp-algorithms.com/algebra/euclid-algorithm.html
# Review: ../05_algorithms/exercise_18_shared_unit.py
# From the project root: python grader.py 06 23
# Grading: Implement shared_blocks(left, right). Return the result without modifying the inputs.

# TODO 1 - Read two nonempty uppercase strings. Count every positive block length for which
#   both strings are made entirely of repetitions of the same block. Include a single
#   full-length copy when applicable.


# TODO 2 - Return a count, not the blocks. Reject lengths that divide both sizes but fail the
#   text check.
#   shared_blocks("AAAA","AAAAAAAA") -> 3
#   shared_blocks("ABAB","ABABAB") -> 1


# TODO 3 - Verify "AB" and "BA" give 0 despite equal lengths. Check "AAAA" and "AAAAAAAA" for
#   three valid sizes, 1, 2 and 4.


# Next challenge: Greatest Common Divisor of Strings
# https://leetcode.com/problems/greatest-common-divisor-of-strings/description/
# Use the same repetition test when selecting the largest valid text block instead of
#   counting all valid sizes.
