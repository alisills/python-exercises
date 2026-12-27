# 21 · Harvest route — Grid dynamic programming
# Each grid position can depend on neighboring positions already processed. Unreachable
#   states need a distinct marker.
# Study: https://usaco.guide/gold/paths-grids
# Review: ../05_algorithms/exercise_16_journeys.py
# From the project root: python grader.py 06 21
# Grading: Implement harvest(grid). Return the result without modifying the inputs.

# TODO 1 - Move only right or down from the top left to the bottom right of a nonempty
#   rectangular list of lists. Each cell holds a nonnegative reward or None for a barrier.


# TODO 2 - Return the maximum reward collected including both endpoints. Return None if no
#   route exists, including a blocked endpoint.
#   harvest([[2,1,8],[5,None,1],[1,1,2]]) -> 14
#   harvest([[0]]) -> 0


# TODO 3 - Check [[0]] for reward 0 and [[None]] for None. Verify that a blocked finish is
#   unreachable even if its neighbors are open.


# Next challenge: Unique Paths II
# https://leetcode.com/problems/unique-paths-ii/
# Change the quantity kept at each cell from best reward to number of routes.
