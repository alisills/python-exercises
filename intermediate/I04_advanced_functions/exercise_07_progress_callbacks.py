# I04 · 07 · Progress callbacks
# A callback lets the caller choose what to do when work finishes.
# Study: https://docs.python.org/3.12/library/typing.html#annotating-callable-objects
# From the project root: python grader.py I04 07
# Grading: Use the exact names below. Keep interactive calls under a main guard.

# TODO 1 - Define transform(items, fn, notify) to collect one result per item using fn.


# TODO 2 - Call notify once after each successful item with its one-based position. Return
#   the result list. Propagate errors from fn.


# Self-check: With three items, expect notifications 1, 2, 3. A failing item should not
#   notify.
