# Time windows
#
# Study: Comparisons
# https://docs.python.org/3.12/library/stdtypes.html#comparisons
#
# From the project root: python grader.py 09 09
# Grading: window(events, now) takes (second,source,message) triples. Return dict of positive failure counts in inclusive last 60 seconds.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement window for (second, source, message) triples and an integer current
#   second. Include events from 60 seconds before now through now, including both ends.


# TODO 2 - Count only messages containing "failed password" anywhere, ignoring case. Return
#   a dictionary of counts by source. Exclude future events and zero counts.


# TODO 3 - Use failures from "a" at 0 and 60 and "b" at 61. Verify {"a": 2} at 60 and {"a":
#   1, "b": 1} at 61. Add a success and verify no change.


