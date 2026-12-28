# C15 | Milestone 3 | aggregate
# Summarize activity independently for each service.
# Study: https://docs.python.org/3.12/library/collections.html
# From the project root: python grader.py C15 03
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: aggregate(events). Return a mapping from source to a dictionary with integer ok and
#   fail counts. Include both fields even when one is zero.
# Example arguments [[["web","fail"],["db","ok"],["web","fail"],["db","fail"],["web","ok"]]] ->
#   {"web":{"ok":1,"fail":2},"db":{"ok":1,"fail":1}}

# TODO 1 - Implement aggregate(events) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
