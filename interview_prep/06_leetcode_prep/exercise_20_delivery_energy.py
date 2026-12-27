# 20 · Delivery energy — One-dimensional dynamic programming
# Dynamic programming stores results for smaller decisions so that repeated choices do not
#   require a fresh search.
# Study: https://cp-algorithms.com/dynamic_programming/intro-to-dp.html
# Review: ../05_algorithms/exercise_16_journeys.py
# From the project root: python grader.py 06 20
# Grading: Implement energy(costs). Return the result without modifying the inputs.

# TODO 1 - Start on pad 0 and pay its cost. Move forward 1 or 3 pads at a time. Pay the
#   nonnegative cost of each pad you land on. Finish exactly on the last pad.


# TODO 2 - Return the lowest total cost, including both endpoints. An empty route costs 0.
#   energy([2,9,8,1,3]) -> 6
#   energy([5]) -> 5


# TODO 3 - Check [5] for cost 5 and [1,2,3] for 6. Verify that both the first and last pads
#   contribute to these totals.


# Next challenge: Min Cost Climbing Stairs
# https://leetcode.com/problems/min-cost-climbing-stairs/
# Identify the permitted starting points, step lengths and finish condition in a different
#   cost problem.
