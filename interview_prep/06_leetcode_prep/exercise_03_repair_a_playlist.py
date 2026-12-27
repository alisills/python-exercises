# 03 · Repair a playlist — Two pointers
# A read position inspects each slot. A write position marks the next place for a retained
#   song.
# Study: https://usaco.guide/silver/two-pointers
# Review: ../05_algorithms/exercise_03_compact.py
# From the project root: python grader.py 06 03
# Grading: Implement repair_playlist(slots). Update the list in place.

# TODO 1 - Work in place on a list of strings. Remove each "SKIP" from the active part while
#   keeping all other titles in order, including duplicates.


# TODO 2 - Fill the unused tail with "FREE". Return the number of removed entries. Keep the
#   same list length and aim for constant extra space.
#   repair_playlist(["SKIP","B","SKIP","A"]) -> 2, list becomes ["B","A","FREE","FREE"]
#   repair_playlist([]) -> 0, list stays []


# TODO 3 - Check ["x","SKIP","x"]. Assert a return of 1 and verify that the original list now
#   contains ["x","x","FREE"].


# Next challenge: Move Zeroes
# https://leetcode.com/problems/move-zeroes/
# Use the same stable in-place movement with a numeric marker and the site's required return
#   convention.
