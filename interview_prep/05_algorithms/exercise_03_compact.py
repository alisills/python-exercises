# Read and write positions
# A read position visits each input. A write position marks the next available slot. Preserve
#   the order of retained items.
# Study: https://usaco.guide/silver/two-pointers
# From the project root: python grader.py 05 03
# Grading: Implement compact(items). Change the supplied list in place.

# TODO 1 - Skip None entries in a list of integers. Write the remaining integers into the
#   front of the same list, without changing its length.


# TODO 2 - Return the number of retained items. The grader checks the prefix of that length
#   and ignores the remaining slots.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   compact([None, 4, None, 0]) -> 2 with prefix [4, 0]
#   compact([]) -> 0 with prefix []


