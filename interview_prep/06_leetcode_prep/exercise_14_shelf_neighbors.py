# 14 · Shelf neighbors — Binary search trees
# In a binary search tree all left descendants are smaller and all right descendants are
#   larger. Values are distinct integers.
# Study: https://visualgo.net/en/bst
# Review: ../05_algorithms/exercise_11_leaf_values.py
# From the project root: python grader.py 06 14
# Grading: Implement shelf_neighbors(root, target). Return the result without modifying the inputs.
# The grader supplies node objects. The examples show the input data as arguments.

# TODO 1 - Find the closest stored value strictly below target and the closest strictly
#   above. Skip any exact match. Nodes expose val, left and right.


# TODO 2 - Return (lower, higher), using None for either missing neighbor. Examples show
#   nested (value, left, right) triples.
#   Arguments ((5,(2,None,None),(9,None,None)),5) -> (2,9)
#   Arguments ((5,None,None),8) -> (5,None)


# TODO 3 - Check that a root 5 with left child 2 and target 1 gives (None,2). For target 5,
#   verify the equal node is excluded from both neighbors.


# Next challenge: Range Sum of BST
# https://leetcode.com/problems/range-sum-of-bst/
# Use the same ordering to decide which branches can contribute to a range total.
