# F10 · 10 · Word totals
# Counting the same word across multiple lines requires a single shared collection of counts.
# Study: https://docs.python.org/3.12/tutorial/inputoutput.html
# From the project root: python grader.py F10 10
# Grading: Implement word_totals(path). Use pathlib.Path arguments and UTF-8. Examples use
#   JSON notation (null means Python None).
# Example: source "Red blue\nRED" -> expected {"red":2,"blue":1}
# Example: source "" -> expected {}

# TODO 1 - Define word_totals(path). Read from the supplied path without changing it.


# TODO 2 - Split on whitespace, ignore capitalization and keep punctuation. Return a
#   dictionary of word counts.


# TODO 3 - Write a local test using a temporary path for this case: source "Hi HI!" ->
#   expected {"hi":1,"hi!":1}


