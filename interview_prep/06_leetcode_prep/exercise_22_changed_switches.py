# 22 · Changed switches — Bit manipulation
# A bit position represents one switch. Position zero is the least significant bit.
# Study: https://cp-algorithms.com/algebra/bit-manipulation.html
# Review: ../05_algorithms/exercise_17_binary_digits.py
# From the project root: python grader.py 06 22
# Grading: Implement switch_changes(before, after). Return the result without modifying the inputs.

# TODO 1 - Compare two nonnegative integer masks. Find positions that changed from on to off
#   or from off to on.


# TODO 2 - Return all changed positions in ascending order. Match leading zeros as needed and
#   return [] for identical masks.
#   switch_changes(10,5) -> [0,1,2,3]
#   switch_changes(8,8) -> []


# TODO 3 - Check a change from 0 to 13 for [0,2,3]. Assert the number of returned positions
#   is 3. Repeat with 13 to 13 and expect zero changes.


# Next challenge: Number of 1 Bits
# https://leetcode.com/problems/number-of-1-bits/
# Count set bits after learning how individual bit positions represent state.
