# C15 | Milestone 5 | publish
# Save a daily report for the fictional operations team.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py C15 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: publish(path, lines, threshold). Consume a single-pass iterator of raw lines. Return
#   sources, alerts and rejected as one dictionary and replace or create the UTF-8 JSON file with
#   that report. The grader supplies a temporary Path first. See sample.json for file data.
# Example arguments [[" Web, fail ","db,ok","bad","web,fail","DB,FAIL","web,ok"],2] ->
#   {"sources":{"web":{"ok":1,"fail":2},"db":{"ok":1,"fail":1}},"alerts":["web"],"rejected":1}

# TODO 1 - Implement publish(path, lines, threshold) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
