# C13 | Milestone 5 | monitor
# Report changes since the supplied baseline.
# Study: https://docs.python.org/3.12/library/hashlib.html
# From the project root: python grader.py C13 05
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: monitor(folder, before). Compare current files with before. Return a dictionary with
#   changes (the compare report) and count (total affected names). Preserve all files and the
#   baseline. The grader supplies a temporary Path first. See sample.json for file data.
# Example arguments
#   [{"a.txt":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","gone":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad"}]
#   -> {"changes":{"added":["b.txt"],"removed":["gone"],"changed":["a.txt"]},"count":3}

# TODO 1 - Implement monitor(folder, before) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
