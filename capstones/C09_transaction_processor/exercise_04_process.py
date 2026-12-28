# C09 | Milestone 4 | process
# Produce a receipt for a batch of point transfers.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C09 04
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: process(balances, requests). Process first occurrences only. Skip invalid transfers
#   and return a dictionary with balances and rejected (invalid IDs in encounter order). Even
#   rejected IDs are consumed.
# Example arguments [{"a":100,"b":5},[["t1","a","b",40],["t2","b","a",10]]] ->
#   {"balances":{"a":70,"b":35},"rejected":[]}

# TODO 1 - Implement process(balances, requests) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
