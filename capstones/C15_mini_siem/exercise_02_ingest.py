# C15 | Milestone 2 | ingest
# Measure data quality while reading the feed.
# Study: https://docs.python.org/3.12/library/itertools.html
# From the project root: python grader.py C15 02
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: ingest(lines). Consume a single-pass iterator of lines. Return a dictionary with
#   events (valid normalized events in order) and rejected (number of invalid lines).
# Example arguments [[" Web, fail ","db,ok","bad","web,fail","DB,FAIL","web,ok"]] ->
#   {"events":[["web","fail"],["db","ok"],["web","fail"],["db","fail"],["web","ok"]],"rejected":1}

# TODO 1 - Implement ingest(lines) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
