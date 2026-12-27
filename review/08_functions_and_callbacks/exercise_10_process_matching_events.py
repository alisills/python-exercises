# Event processor
#
# Study: Functions as arguments
# https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions
#
# From the project root: python grader.py 08 10
# Grading: process(messages, rule, report) calls report with each matching message.
# Run local checks under a main guard. The grader imports this file.

# TODO 1 - Implement process for messages and two callables. Call rule on each message to
#   obtain a Boolean decision.


# TODO 2 - Pass each matching message unchanged to report once, in arrival order. Skip
#   nonmatches and keep display outside process.


# TODO 3 - Capture reported messages in a list. For ["X", "", "y"], verify a nonempty rule
#   reports ["X", "y"] and an uppercase rule reports ["X"].


