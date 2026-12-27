# Type review
#
# Study: Runtime limits of annotations
# https://docs.python.org/3.12/library/typing.html
#
# From the project root: python grader.py 07 10
# Grading: Annotate summary(records) with list[dict[str,str]] and dict[str,int]. Count failures by source using source and message fields. Raise ValueError for missing fields.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement summary with records annotated as list[dict[str, str]] and a dict[str,
#   int] result. Raise ValueError for any record missing source or message.


# TODO 2 - Count messages containing "failed password" ignoring case. Return counts keyed
#   by source and omit sources with no matching messages.


# TODO 3 - Check a success from "A" and two failures from "B" for {"B": 2}. Verify that a
#   record missing either required field raises ValueError.


