# 07 · Previous higher readings — Monotonic stacks
# A monotonic stack keeps candidate positions ordered by their values. Equal heights need a
#   deliberate rule.
# Study: https://usaco.guide/gold/stacks
# Review: ../05_algorithms/exercise_06_stack_depth.py
# From the project root: python grader.py 06 07
# Grading: Implement previous_peak(values). Return the result without modifying the inputs.

# TODO 1 - For each integer reading, find the nearest earlier reading that is strictly
#   higher. Equal readings do not qualify.


# TODO 2 - Return that earlier position for each reading, or -1 if absent. Use zero-based
#   positions and aim for linear time.
#   previous_peak([4,2,2,5,1]) -> [-1,0,0,-1,3]
#   previous_peak([3,3]) -> [-1,-1]


# TODO 3 - Check [4,4,2] for [-1,-1,1]. Reverse the scan direction in a separate check and
#   verify the first strictly higher reading after 2 in [2,4,4] is one step away.


# Next challenge: Daily Temperatures
# https://leetcode.com/problems/daily-temperatures/
# Switch from an earlier greater value to a later one and report a distance.
