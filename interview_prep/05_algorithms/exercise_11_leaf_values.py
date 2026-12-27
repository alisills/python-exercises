# Recursion and tree traversal
# A recursive call processes a smaller subtree. A leaf has no children, and None represents
#   an empty subtree.
# Study: https://cp-algorithms.com/graph/depth-first-search.html
# From the project root: python grader.py 05 11
# Grading: Implement leaf_values(tree). Keep the inputs unchanged.

# TODO 1 - Use nested (value, left, right) tuples. Visit the entire left subtree before the
#   right. Stop at missing nodes.


# TODO 2 - Return a list of leaf values from left to right. A lone root is also a leaf.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   leaf_values((4,(1,None,None),(7,None,None))) -> [1,7]
#   leaf_values(None) -> []


