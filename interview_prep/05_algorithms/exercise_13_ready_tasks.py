# Dependency counts
# An incoming edge is an unmet prerequisite. A task can start when none remain.
# Study: https://cp-algorithms.com/graph/topological-sort.html
# From the project root: python grader.py 05 13
# Grading: Implement ready_tasks(n, edges). Keep the inputs unchanged.

# TODO 1 - Create an incoming edge count for every task numbered 0 through n minus 1. A pair
#   (a, b) requires a before b.


# TODO 2 - Return the sorted task IDs that can start immediately, including isolated tasks.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   ready_tasks(4,[(0,2),(1,2)]) -> [0,1,3]
#   ready_tasks(2,[(0,1),(1,0)]) -> []


