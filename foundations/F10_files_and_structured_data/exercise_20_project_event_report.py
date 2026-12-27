# F10 · 20 · Project event report
# Project. Read events, validate rows, group failures and save a report. Build smaller
#   helpers if useful.
# Study: https://docs.python.org/3.12/library/csv.html
# From the project root: python grader.py F10 20
# Grading: Implement event_report(path, report_path). Use pathlib.Path arguments and UTF-8.
#   Examples use JSON notation (null means Python None).
# Example: source "source,status\nweb,Failed\ndb,ok\n,failed\n" -> report
#   {"valid":2,"rejected":1,"failures":{"web":1}}
# Example: source "source,status\n" -> report {"valid":0,"rejected":0,"failures":{}}

# TODO 1 - Define event_report(path, report_path). Keep the input file unchanged.


# TODO 2 - Read CSV with source,status headers. Trim both fields. Accept a nonempty source
#   and status ok or failed ignoring case. Replace the JSON report with valid (count of
#   accepted rows), rejected (count of invalid rows) and failures (positive failure counts by
#   exact trimmed source).


# TODO 3 - Write a local test using a temporary path for this case: source
#   "source,status\n\"north,west\",failed\n" -> report
#   {"valid":1,"rejected":0,"failures":{"north,west":1}}


