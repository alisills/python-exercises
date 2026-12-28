# C11 | Milestone 5 | audit
# Summarize a time window for the training team.
# Study: https://docs.python.org/3.12/library/collections.html
# From the project root: python grader.py C11 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: audit(events, now, span, threshold). Return failures, streaks and flagged in a
#   dictionary calculated only within the inclusive window. Begin each window with empty streaks.
# Example arguments
#   [[[0,"Jo","fail"],[3,"Jo","ok"],[8,"Jo","fail"],[9,"Bo","fail"],[10,"Jo","fail"]],10,10,2] ->
#   {"failures":{"Jo":3,"Bo":1},"streaks":{"Jo":2,"Bo":1},"flagged":["Jo"]}

# TODO 1 - Implement audit(events, now, span, threshold) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
