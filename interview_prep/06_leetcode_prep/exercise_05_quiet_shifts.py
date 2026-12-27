# 05 · Quiet shifts — Sliding windows
# Adjacent windows share most of their entries. Keep a running measurement as the boundaries
#   move.
# Study: https://usaco.guide/silver/two-pointers
# Review: ../05_algorithms/exercise_05_pair_totals.py
# From the project root: python grader.py 06 05
# Grading: Implement quiet_shifts(noise, width, limit). Return the result without modifying the inputs.

# TODO 1 - Read integer noise readings, a positive window width and an integer limit. Include
#   overlapping windows of exactly that width.


# TODO 2 - Return the zero-based start positions whose window sum is at most limit. If no
#   full window fits, return an empty list.
#   quiet_shifts([2,1,3,0],2,3) -> [0,2]
#   quiet_shifts([1,1,1],2,2) -> [0,1]


# TODO 3 - For [2,4,0] and width 2, check that limit 4 returns [1]. Verify the larger window
#   sum is 6 and its average is 3.


# Next challenge: Maximum Average Subarray I
# https://leetcode.com/problems/maximum-average-subarray-i/
# Use the same fixed-width updates to optimize an average instead of collecting positions.
