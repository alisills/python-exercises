# C11 | Milestone 1 | window
# Focus the investigation on a particular period.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C11 01
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: window(events, now, span). Return events between now minus span and now inclusive,
#   preserving order. Times and span are nonnegative.
# Example arguments
#   [[[0,"Jo","fail"],[3,"Jo","ok"],[8,"Jo","fail"],[9,"Bo","fail"],[10,"Jo","fail"]],9,6] ->
#   [[3,"Jo","ok"],[8,"Jo","fail"],[9,"Bo","fail"]]

# TODO 1 - Implement window(events, now, span) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
