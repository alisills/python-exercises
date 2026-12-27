# 09 · Breaks in studio bookings — Intervals and sorting
# Sorting by start time makes it possible to track how far the booked period extends.
# Study: https://docs.python.org/3.12/howto/sorting.html#key-functions
# Review: ../05_algorithms/exercise_08_book_rooms.py
# From the project root: python grader.py 06 09
# Grading: Implement studio_breaks(bookings). Return the result without modifying the inputs.

# TODO 1 - Read unsorted (start, end) integer pairs with start below end. Treat overlapping
#   and touching bookings as uninterrupted work.


# TODO 2 - Return only positive gaps between bookings as ordered (start, end) tuples. Exclude
#   time before the first booking and after the last.
#   studio_breaks([(6,8),(1,4),(2,3),(8,9)]) -> [(4,6)]
#   studio_breaks([]) -> []


# TODO 3 - Assert that [(1,8),(2,4),(5,7)] has no gap. Check [(1,2),(2,3)] too. Neither
#   nesting nor touching creates a break.


# Next challenge: Merge Intervals
# https://leetcode.com/problems/merge-intervals/
# Return the covered periods instead of the uncovered gaps.
