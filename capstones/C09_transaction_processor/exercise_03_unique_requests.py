# C09 | Milestone 3 | unique requests
# Handle retries in a stream of requests.
# Study: https://docs.python.org/3.12/library/itertools.html
# From the project root: python grader.py C09 03
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: unique_requests(requests). Yield the first request per ID in input order from a
#   single-pass iterator. Return a lazy iterator. Ignore later copies even with different
#   amounts.
# Example arguments [[["t1","a","b",40],["t1","b","a",1],["t2","b","a",10]]] -> yielded items
#   [["t1","a","b",40],["t2","b","a",10]]

# TODO 1 - Implement unique_requests(requests) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
