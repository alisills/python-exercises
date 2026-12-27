# F10 · 14 · Write summary
# Reading a source and writing a report require separate paths. The grader compares parsed
#   JSON, so spacing and key order are flexible.
# Study: https://docs.python.org/3.12/library/json.html
# From the project root: python grader.py F10 14
# Grading: Implement write_summary(path, report_path). Use pathlib.Path arguments and UTF-8.
#   Examples use JSON notation (null means Python None).
# Example: source "[1,3,5]" -> report {"count":3,"total":9}
# Example: source "[]" -> report {"count":0,"total":0}

# TODO 1 - Define write_summary(path, report_path). Keep the input file unchanged.


# TODO 2 - Read a JSON array of integers. Replace the report with a JSON object containing
#   count and total.


# TODO 3 - Write a local test using a temporary path for this case: source "[-2,1]" -> report
#   {"count":2,"total":-1}


