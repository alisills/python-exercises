# F10 · 19 · Source counts
# Filtering before counting avoids creating entries that have no matching events.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 19
# Grading: Implement source_counts(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source
#   "[{\"source\":\"db\",\"status\":\"FAILED\"},{\"source\":\"ui\",\"status\":\"ok\"}]" ->
#   expected {"db":1}
# Example: source "[]" -> expected {}

# TODO 1 - Define source_counts(path). Read from the supplied path without changing it.


# TODO 2 - Read a JSON list of records with source and status strings. Count status "failed"
#   ignoring case. Return a dictionary of positive counts by exact source.


# TODO 3 - Write a local test using a temporary path for this case: source
#   "[{\"source\":\"a\",\"status\":\"failed\"},{\"source\":\"a\",\"status\":\"Failed\"}]" ->
#   expected {"a":2}


