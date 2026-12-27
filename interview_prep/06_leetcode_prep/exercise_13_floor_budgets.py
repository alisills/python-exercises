# 13 · Floor budgets — Trees and breadth-first search
# Breadth-first search visits a tree by depth. Each node exposes val, left and right. Missing
#   children are None.
# Study: https://cp-algorithms.com/graph/breadth-first-search.html
# Review: ../05_algorithms/exercise_12_distances.py
# From the project root: python grader.py 06 13
# Grading: Implement floor_budgets(root). Return the result without modifying the inputs.
# The grader supplies node objects. The examples show the input data as arguments.

# TODO 1 - Start at depth zero and group integer values by their depth. Examples show nested
#   (value, left, right) triples.


# TODO 2 - Return the sum at each depth in a list, beginning with the root. An empty tree
#   gives an empty list.
#   Arguments ((5,(2,None,(3,None,None)),(7,None,None)),) -> [5,9,3]
#   Arguments (None,) -> []


# TODO 3 - Assert that children 2 and 7 give a second-level total of 9. Also collect the
#   original values at that level and verify their left-to-right order is [2,7].


# Next challenge: Binary Tree Level Order Traversal
# https://leetcode.com/problems/binary-tree-level-order-traversal/
# Keep all values for each level instead of aggregating them.
