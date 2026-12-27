# 04 · Meter changes — Prefix sums
# A prefix total summarizes all entries before a position. Reuse those totals for many
#   requests.
# Study: https://usaco.guide/silver/prefix-sums
# Review: ../05_algorithms/exercise_04_prefix_totals.py
# From the project root: python grader.py 06 04
# Grading: Implement meter_changes(readings, spans). Return the result without modifying the inputs.

# TODO 1 - Read a list of signed daily changes and a list of (start, stop) pairs. Use
#   zero-based positions and exclude stop. All spans are valid.


# TODO 2 - Return a list of span totals in request order, with 0 for empty spans. Aim to
#   process each request in constant time after preparation.
#   meter_changes([3,-1,4,2],[(0,2),(1,4),(2,2)]) -> [2,5,0]
#   meter_changes([],[(0,0)]) -> [0]


# TODO 3 - For [3,-1,4], check that spans (0,3) and (2,3) return [6,4]. Include the last
#   reading by setting stop one past its position.


# Next challenge: Range Sum Query - Immutable
# https://leetcode.com/problems/range-sum-query-immutable/
# Adapt your interval convention to a query object with inclusive endpoints.
