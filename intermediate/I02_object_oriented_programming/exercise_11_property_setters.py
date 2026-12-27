# I02 · 11 · Property setters
# A setter can reject an update before changing existing state.
# Study: https://docs.python.org/3.12/library/functions.html#property
# From the project root: python grader.py I02 11
# Grading: Use the exact names below. Keep interactive calls under a main guard.

# TODO 1 - Define Gauge(value) with a writable value property for percentages.


# TODO 2 - Reject assignments below 0 or above 100 with ValueError during construction and
#   later updates. Keep the last valid value.


# Self-check: Start at 20, change to 100 and try 101. The last value must remain 100.
