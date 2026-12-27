# Integration
#
# Study: Reading a JSON document
# https://docs.python.org/3.12/library/json.html#json.load
#
# From the project root: python grader.py 10 10
# Grading: Test target(log_path, report_path) using temporary pathlib paths. UTF-8 log lines "A failed password" and "B failed password" should produce JSON object with A and B each 1. Empty log produces {}. Write unittest.TestCase methods in this file using the grader-provided global target.

# TODO 1 - In a unittest.TestCase test, create temporary log and report paths using
#   pathlib. Write two UTF-8 log lines in order, "A failed password" then "B failed
#   password".


# TODO 2 - Call target with the log path followed by the report path. Parse the report as
#   JSON and assert the complete object equals {"A": 1, "B": 1}.


# TODO 3 - Empty the input log and call target again. Read the new report and assert the
#   parsed object is {}.


