# 01 · Repeat visitors — Arrays and sets
# A set can track which names have appeared without searching the whole list again.
# Study: https://docs.python.org/3.12/tutorial/datastructures.html#sets
# Review: ../05_algorithms/exercise_02_tally.py
# From the project root: python grader.py 06 01
# Grading: Implement repeat_visitors(names). Return the result without modifying the inputs.

# TODO 1 - Read a list of case-sensitive names in arrival order. Identify the second visit by
#   each person.


# TODO 2 - Return each returning name once, in order of its second visit. Ignore third and
#   later visits.
#   repeat_visitors(["Jo","Bo","Bo","Jo","Bo"]) -> ["Bo","Jo"]
#   repeat_visitors([]) -> []


# TODO 3 - Assert that ["A","a","A"] gives ["A"]. For a new duplicate check, verify that a
#   nonempty result signals a repeated name.


# Next challenge: Contains Duplicate
# https://leetcode.com/problems/contains-duplicate/
# Track membership, then simplify the result to a yes or no decision.
