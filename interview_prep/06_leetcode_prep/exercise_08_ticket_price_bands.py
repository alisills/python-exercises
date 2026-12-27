# 08 · Ticket price bands — Binary search
# Binary search locates a boundary in sorted data. The side chosen for equality affects
#   duplicates.
# Study: https://docs.python.org/3.12/library/bisect.html
# Review: ../05_algorithms/exercise_07_locate.py
# From the project root: python grader.py 06 08
# Grading: Implement price_counts(prices, limits). Return the result without modifying the inputs.

# TODO 1 - Read ascending integer prices and a list of spending limits. Keep the prices
#   sorted and unchanged.


# TODO 2 - Return how many prices are affordable at each limit, including exact ties. Aim for
#   logarithmic time per limit.
#   price_counts([2,4,4,9],[4,1,10,3]) -> [3,0,4,1]
#   price_counts([],[5]) -> [0]


# TODO 3 - Check [2,4,9] with limits [1,4,10] for [0,2,3]. Also check that just one price is
#   strictly below 4, even though two are affordable.


# Next challenge: Search Insert Position
# https://leetcode.com/problems/search-insert-position/
# Find an insertion boundary in a sorted array and handle an exact match.
