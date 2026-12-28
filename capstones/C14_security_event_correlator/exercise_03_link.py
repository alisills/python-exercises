# C14 | Milestone 3 | link
# Associate acceptances with earlier denials.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C14 03
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: link(events). For chronological events return links in acceptance order. A denial
#   replaces that account's pending denial. Acceptance consumes it once. Ignore acceptance
#   without a pending denial.
# Example arguments
#   [[[0,"A","denied"],[1,"B","denied"],[2,"A","denied"],[3,"A","accepted"],[5,"B","accepted"],[7,"A","accepted"]]]
#   -> [["A",2,3],["B",1,5]]

# TODO 1 - Implement link(events) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
