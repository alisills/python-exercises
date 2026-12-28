# C10 | Milestone 5 | publish
# Publish the week's results as structured data.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py C10 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: publish(path, lines, limit). Consume a single-pass iterator of source lines. Replace
#   or create the UTF-8 JSON report at path and return the same dictionary. Empty input gives
#   total zero and groups []. The grader supplies a temporary Path first. See sample.json for
#   file data.
# Example arguments [["Z,2","","A,3"," Z,5 "],3] -> {"total":10,"groups":[["Z",7],["A",3]]}

# TODO 1 - Implement publish(path, lines, limit) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
