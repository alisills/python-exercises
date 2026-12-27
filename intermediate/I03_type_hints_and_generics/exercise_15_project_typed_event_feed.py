# I03 · 15 · Project typed event feed
# Annotations help callers but incoming dictionaries still need validation.
# Study: https://docs.python.org/3.12/library/typing.html#typing.TypedDict
# From the project root: python grader.py I03 15
# Grading: Use the exact names below. Keep interactive calls under a main guard.

# TODO 1 - Define Event as a TypedDict with required source and message strings. Annotate
#   summarize(events) with list[Event] and dict[str, int].


# TODO 2 - Count events by source. Raise ValueError for a missing field or a nonstring field.
#   Return an empty dictionary for no events.


# Self-check: Two events from A should count twice. Try a record without a message.
