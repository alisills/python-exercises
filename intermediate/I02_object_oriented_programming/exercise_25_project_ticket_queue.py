# I02 · 25 · Project ticket queue
# Project. Combine instance state, validation and a report callers can inspect.
# Study: https://docs.python.org/3.12/library/collections.html
# From the project root: python grader.py I02 25
# Grading: Use the exact names below. Keep interactive calls under a main guard.

# TODO 1 - Define Queue() with add(code) accepting a unique nonblank string. Reject blank or
#   duplicate active codes with ValueError. take() removes and returns the oldest code or
#   None if empty.


# TODO 2 - Implement report() returning a dictionary with waiting for the number still queued
#   and served for the total removed. Each queue has independent counts.


# Self-check: Add A and B, then serve one. Expect A and a report with waiting 1 and served 1.
