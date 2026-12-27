# Prefix trees
# A trie is a tree of characters. Words sharing a starting sequence share a path from the
#   root.
# Study: https://cs50.harvard.edu/x/notes/5/
# From the project root: python grader.py 05 14
# Grading: Implement prefix_nodes(words). Keep the inputs unchanged.

# TODO 1 - Build a trie from lowercase strings. Add a node only when a character extends a
#   path that does not yet exist.


# TODO 2 - Return the number of distinct nonempty prefix nodes. Exclude the root and do not
#   count a repeated word twice.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   prefix_nodes(["cat","car","cat"]) -> 4
#   prefix_nodes([]) -> 0


