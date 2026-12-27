# 15 · Garden fencing — Matrices and depth-first search
# A component contains cells reachable through shared edges. Mark visited positions to avoid
#   cycles.
# Study: https://cp-algorithms.com/graph/depth-first-search.html
# Review: ../05_algorithms/exercise_11_leaf_values.py
# From the project root: python grader.py 06 15
# Grading: Implement fence_length(grid, row, col). Return the result without modifying the inputs.

# TODO 1 - Read a rectangular list of strings using X for planted cells and . for empty
#   cells. Start at a valid zero-based row and column. Empty starts return 0.


# TODO 2 - Return the number of exposed unit edges of this planted component. Count
#   boundaries and edges against empty cells. Ignore diagonal neighbors.
#   fence_length(["XX.","X.X"],0,0) -> 8
#   fence_length(["X"],0,0) -> 4


# TODO 3 - Check a two-by-two block of X cells for perimeter 8. Add a separate test with only
#   diagonal X cells and assert the starting component has perimeter 4.


# Next challenge: Flood Fill
# https://leetcode.com/problems/flood-fill/
# Traverse the same kind of region while changing its color instead of measuring its
#   boundary.
