# C14 | Milestone 5 | correlate
# Reconstruct the relevant pairs from an unsorted log.
# Study: https://docs.python.org/3.12/library/functions.html
# From the project root: python grader.py C14 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: correlate(events, span). Put unsorted events in chronological order, link them and
#   return recent links in acceptance order. Use the same tie and consumption rules.
# Example arguments
#   [[[7,"A","accepted"],[5,"B","accepted"],[3,"A","accepted"],[2,"A","denied"],[1,"B","denied"],[0,"A","denied"]],1]
#   -> [["A",2,3]]

# TODO 1 - Implement correlate(events, span) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
