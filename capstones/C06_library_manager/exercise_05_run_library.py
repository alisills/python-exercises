# C06 | Milestone 5 | run library
# Reconcile a shift of loans and returns.
# Study: https://docs.python.org/3.12/library/dataclasses.html
# From the project root: python grader.py C06 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: run_library(catalog, loans, actions). Apply actions in order and return a dictionary
#   with loans and available. Raise ValueError for any illegal loan or return.
# Example arguments
#   [{"B":"Sea","A":"Sun","C":"Sea"},{"A":"Jo"},[["borrow","B","Bo"],["return","A","Jo"]]] ->
#   {"loans":{"B":"Bo"},"available":["C","A"]}

# TODO 1 - Implement run_library(catalog, loans, actions) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
