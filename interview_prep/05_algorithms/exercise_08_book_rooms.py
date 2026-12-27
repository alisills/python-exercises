# Sorting and greedy choice
# A greedy algorithm commits to one choice at a time. Earlier finishes leave more room for
#   later bookings.
# Study: https://usaco.guide/bronze/intro-greedy
# From the project root: python grader.py 05 08
# Grading: Implement book_rooms(slots). Keep the inputs unchanged.

# TODO 1 - Read unsorted (start, end) integer pairs with start below end. Consider them in
#   order of earliest finish. Touching bookings are compatible.


# TODO 2 - Return the largest number of nonoverlapping bookings that can fit in one room.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   book_rooms([(0,8),(1,3),(3,5)]) -> 2
#   book_rooms([]) -> 0


