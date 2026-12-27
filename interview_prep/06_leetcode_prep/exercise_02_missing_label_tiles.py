# 02 · Missing label tiles — Strings and hash maps
# A frequency table records how many copies of each character remain.
# Study: https://docs.python.org/3.12/library/collections.html#collections.Counter
# Review: ../05_algorithms/exercise_02_tally.py
# From the project root: python grader.py 06 02
# Grading: Implement missing_tiles(stock, label). Return the result without modifying the inputs.

# TODO 1 - Use each letter in stock at most once to build label from left to right. Inputs
#   are lowercase letters.


# TODO 2 - Return the missing letters as a string in request order, including repeated
#   shortages.
#   missing_tiles("aba","baaca") -> "ca"
#   missing_tiles("","zz") -> "zz"


# TODO 3 - Check that stock "aab" satisfies "aba" but leaves "b" missing from "abb". Equal
#   length alone cannot confirm matching letter counts.


# Next challenge: Valid Anagram
# https://leetcode.com/problems/valid-anagram/
# Compare character inventories when both strings must use exactly the same counts.
