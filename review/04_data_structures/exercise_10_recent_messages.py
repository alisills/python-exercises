# Recent events
#
# Study: Bounded queues
# https://docs.python.org/3.12/library/collections.html#collections.deque
#
# From the project root: python grader.py 04 10
# Grading: recent(events) as in 04/08, keeping last three per source.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement recent for a sequence of (source, message) pairs. Keep up to three
#   most recent messages independently for each source.


# TODO 2 - Return a dictionary of message lists in oldest-to-newest order within each
#   retained group. Preserve sources with fewer than three messages.


# TODO 3 - Send "1", "2", "3", "4" from "a" with "x" from "b" between the first two. Assert
#   {"a": ["2", "3", "4"], "b": ["x"]}.


