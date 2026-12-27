# I07 · 16 · Extract IP addresses
# A log line may contain several addresses and other dotted numbers. Use re to
# check the shape of each token, then validate the four numeric parts separately.
# Study: https://docs.python.org/3.12/library/re.html#re.fullmatch
# From the project root: python grader.py I07 16
# Grading: Return a list of strings. The grader supplies one line of text.

# TODO 1 - Import re and define extract_ips(text). Split the line on whitespace.
#   Use re to match whole tokens with exactly four groups of ASCII digits
#   separated by literal dots. Skip tokens with attached punctuation or labels.


# TODO 2 - Accept only parts from 0 through 255. A single 0 is valid, but 00
#   and 01 are invalid. Return the valid IPv4 strings in their original order,
#   including duplicates. Return an empty list if nothing matches.


# Self-check: extract_ips("src 192.0.2.4 256.1.1.1 dst 198.51.100.7") should
#   return ["192.0.2.4", "198.51.100.7"].
