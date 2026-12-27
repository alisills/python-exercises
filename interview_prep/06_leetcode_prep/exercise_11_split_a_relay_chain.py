# 11 · Split a relay chain — Linked lists
# Practice moving two references along the same chain at different speeds. Nodes have val and
#   next. The last node points to None.
# Study: https://visualgo.net/en/list
# Review: ../05_algorithms/exercise_09_walk_links.py
# From the project root: python grader.py 06 11
# Grading: Implement relay_split(head). Return the result without modifying the inputs.
# The grader supplies node objects. The examples show the input data as arguments.

# TODO 1 - Split a finite chain into two equal halves. For odd lengths omit the central node.
#   Locate the last node of the first half and the first node of the second half without
#   converting the chain to a list.


# TODO 2 - Return the two boundary values as a tuple. Return None for a chain with fewer than
#   two nodes. Use constant extra space. Examples show the values in chain order.
#   Arguments (["A","B","C","D"],) -> ("B","C")
#   Arguments ([1,2,3,4,5],) -> (2,4)


# TODO 3 - Check chains of lengths 2 and 3. Values [2,3] give (2,3) and [1,2,3] give (1,3).
#   Verify that you skip the center only for odd lengths.


# Next challenge: Middle of the Linked List
# https://leetcode.com/problems/middle-of-the-linked-list/
# Use the faster reference to distinguish even and odd lengths. On the website, return a node
#   rather than a pair of values.
