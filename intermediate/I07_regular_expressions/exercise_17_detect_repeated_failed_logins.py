# I07 · 17 · Detect repeated failed logins
# A fictional service records one login per line. A capture group lets you
# pull the account name out of a matching record before counting failures.
# Study: https://docs.python.org/3.12/howto/regex.html#grouping
# From the project root: python grader.py I07 17
# Grading: Return a dictionary. The grader supplies a list of strings and
#   a positive integer threshold. Each call represents a separate batch.

# TODO 1 - Import re and define failed_logins(lines, threshold). Count failures
#   per user. Match the entire line: uppercase FAIL, one ordinary space, then
#   one or more lowercase ASCII letters. Ignore malformed lines and successful
#   logins such as "OK sam". A success does not reset the count.


# TODO 2 - Return a dictionary mapping each user with at least threshold failures
#   to their full count. Include nonconsecutive failures. Return {} if no user
#   qualifies. Keep the input list unchanged.


# Self-check: failed_logins(["FAIL sam", "OK sam", "FAIL jo", "FAIL sam"], 2)
#   should return {"sam": 2}.
