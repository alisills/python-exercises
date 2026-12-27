# F08 · 20 · Project checkout
# Project. Combine smaller operations behind one public function.
# Study: https://docs.python.org/3.12/tutorial/controlflow.html#defining-functions
# From the project root: python grader.py F08 20
# Grading: Implement receipt(prices, discount=0). Use the supplied arguments directly. Return
#   values instead of printing answers.
# Example: receipt([4, 6], 3) -> {"subtotal": 10, "due": 7}
# Example: receipt([]) -> {"subtotal": 0, "due": 0}

# TODO 1 - Define receipt(prices, discount=0). Accept a list of nonnegative integer prices
#   and an optional flat integer discount. Define a subtotal helper in the same file.


# TODO 2 - Return a dictionary with subtotal and due. Apply the discount once and never allow
#   due below zero.


# TODO 3 - Write an assertion under a main guard for this case. receipt([2], discount=5) ->
#   {"subtotal": 2, "due": 0}


