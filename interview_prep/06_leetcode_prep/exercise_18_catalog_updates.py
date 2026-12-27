# 18 · Catalog updates — Tries and prefixes
# A trie shares initial letters between words. A path can exist without being a complete
#   word. Study tries in the linked lecture.
# Study: https://cs50.harvard.edu/x/notes/5/
# Review: ../05_algorithms/exercise_14_prefix_nodes.py
# From the project root: python grader.py 06 18
# Grading: Implement catalog_updates(actions). Return the result without modifying the inputs.

# TODO 1 - Process (operation, text) pairs in order. "add" inserts a lowercase word,
#   including duplicates. "word" counts complete copies and "prefix" counts all entries
#   beginning with the supplied text. Practice using a trie.


# TODO 2 - Return a list of integer answers for queries only. A prefix matches the word
#   itself. Store counts separately for full words and prefixes.
#   catalog_updates([("add","cart"),("word","car"),("prefix","car")]) -> [0,1]
#   catalog_updates([("add","a"),("add","ab"),("word","a"),("prefix","a")]) -> [1,2]


# TODO 3 - Query "x" before inserting it. Add it twice and check the exact count is 2. Query
#   an unrelated prefix and check the answer is 0.


# Next challenge: Implement Trie (Prefix Tree)
# https://leetcode.com/problems/implement-trie-prefix-tree/
# Turn the two kinds of counts into separate Boolean queries and maintain your index across
#   calls.
