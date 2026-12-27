# 12 · Printer availability — Heaps and priority queues
# A min-heap makes the earliest available time easy to retrieve and update.
# Study: https://docs.python.org/3.12/library/heapq.html
# Review: ../05_algorithms/exercise_10_dispatch_order.py
# From the project root: python grader.py 06 12
# Grading: Implement print_schedule(durations, printers). Return the result without modifying the inputs.

# TODO 1 - Start with a positive number of idle printers at time 0. Assign each
#   positive-duration job in arrival order to the next available printer.


# TODO 2 - Return job start times in arrival order. Jobs can start simultaneously. Empty
#   input gives an empty list.
#   print_schedule([4,2,1,3],2) -> [0,0,2,3]
#   print_schedule([],1) -> []


# TODO 3 - For [4,2,1,3] and two printers, assert [0,0,2,3]. Separately use a heap to remove
#   the two largest durations and check they are 4 and 3.


# Next challenge: Last Stone Weight
# https://leetcode.com/problems/last-stone-weight/
# Adapt repeated priority removal to retrieving the largest items first.
