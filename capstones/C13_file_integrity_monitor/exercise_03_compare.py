# C13 | Milestone 3 | compare
# Explain how two inventories differ.
# Study: https://docs.python.org/3.12/library/stdtypes.html
# From the project root: python grader.py C13 03
# Read README.md for the shared input rules. Keep supplied data unchanged.
# Grading: compare(before, after). Return sorted filename lists under added, removed and changed.
#   Changed means present in both with different digests. Omit unchanged names.
# Example arguments
#   [{"a":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","b":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","c":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"},{"a":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","c":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855","z":"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad","d":"e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"}]
#   -> {"added":["d","z"],"removed":["b"],"changed":["a"]}

# TODO 1 - Implement compare(before, after) using the project requirements.


# Self-check: Compare your result with sample.json and try a different input.
# Keep local checks under a main guard.
