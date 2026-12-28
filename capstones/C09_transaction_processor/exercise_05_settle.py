# C09 | Milestone 5 | settle
# Persist the final balances for the next run.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py C09 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: settle(path, requests). Read an existing UTF-8 JSON balance mapping. Process the
#   batch, replace the file with final balances only and return the full process report. The
#   grader supplies a temporary Path first. See sample.json for file data.
# Example arguments [[["t1","a","b",40],["t2","b","a",10]]] ->
#   {"balances":{"a":70,"b":35},"rejected":[]}

# TODO 1 - Implement settle(path, requests) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
