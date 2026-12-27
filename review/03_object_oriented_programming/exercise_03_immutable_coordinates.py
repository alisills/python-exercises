# Immutability
#
# Study: Frozen instances
# https://docs.python.org/3.12/library/dataclasses.html#frozen-instances
#
# From the project root: python grader.py 03 03
# Grading: Point(x,y).move(dx,dy) returns new immutable Point with x,y attributes.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Create Point with read-only numeric attributes x and y. Reject attempts to
#   assign new coordinates after creation.


# TODO 2 - Implement move(dx, dy) to return a separate Point displaced by the supplied
#   horizontal and vertical offsets.


# TODO 3 - Start at (1, 2) and move by (3, -1). Check the new coordinates (4, 1), the
#   original coordinates (1, 2) and an AttributeError when assigning x.


