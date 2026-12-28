# C08 | Milestone 4 | rank
# Decide which eligible documents are most relevant.
# Study: https://docs.python.org/3.12/library/functions.html
# From the project root: python grader.py C08 04
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: rank(documents, ids, words). For distinct candidate IDs, return IDs ordered by
#   descending total occurrences of distinct query terms in each text, then ascending ID. Words
#   are normalized.
# Example arguments [{"b":"Red red fox","a":"Fox!","c":"RED sky"},["c","b"],["red"]] -> ["b","c"]

# TODO 1 - Implement rank(documents, ids, words) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
