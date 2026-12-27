# 19 · Workshop bundles — Backtracking
# Backtracking explores choices and restores state before trying another branch.
# Study: https://usaco.guide/bronze/complete-rec
# Review: ../05_algorithms/exercise_15_routes.py
# From the project root: python grader.py 06 19
# Grading: Implement bundles(costs, budget). Return the result without modifying the inputs.

# TODO 1 - Select workshops by zero-based index from a list of positive costs. Use each index
#   at most once and spend the exact nonnegative budget.


# TODO 2 - Return all qualifying index tuples in lexicographic order, each tuple strictly
#   increasing. The empty tuple is the only selection for budget zero.
#   bundles([2,3,2,5],5) -> [(0,1),(1,2),(3,)]
#   bundles([1,1],1) -> [(0,),(1,)]


# TODO 3 - Check budget zero for [()]. Then check [1,1] at budget 1 for [(0,),(1,)]. Distinct
#   positions must remain separate choices.


# Next challenge: Subsets
# https://leetcode.com/problems/subsets/
# Explore both inclusion and exclusion without a target budget.
