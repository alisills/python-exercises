# 10 · Courier assignments — Greedy choices
# A greedy assignment must save larger capacities for heavier items whenever possible.
# Study: https://usaco.guide/bronze/intro-greedy
# Review: ../05_algorithms/exercise_08_book_rooms.py
# From the project root: python grader.py 06 10
# Grading: Implement unassigned(weights, capacities). Return the result without modifying the inputs.

# TODO 1 - Each courier can carry one package of at most their capacity. Inputs are unsorted
#   lists of positive integers. Match as many packages as possible. Among maximum matchings
#   prefer serving lighter packages first.


# TODO 2 - Return the weights left behind, sorted in ascending order, including duplicates.
#   Keep both input lists unchanged.
#   unassigned([8,2,5],[5,3]) -> [8]
#   unassigned([4,2,3],[4]) -> [3,4]


# TODO 3 - Check [2,2,2] with capacities [2,2]. Verify one package remains and two were
#   served. Neither courier may be reused.


# Next challenge: Assign Cookies
# https://leetcode.com/problems/assign-cookies/
# Identify which values represent requirements and which represent available resources.
#   Report the number of matches on the website.
