# Weighted paths
# Relaxing an edge means checking whether its source offers a cheaper route to its
#   destination.
# Study: https://cp-algorithms.com/graph/dijkstra.html
# From the project root: python grader.py 05 19
# Grading: Implement relax(costs, edges). Keep the inputs unchanged.

# TODO 1 - Read current costs as a list with None for unreachable vertices. Each directed
#   edge is (start, end, weight) with positive weight. Make one pass using only the original
#   costs as starting costs.


# TODO 2 - Return an updated list of minimum costs after at most one extra edge. Preserve the
#   input and skip unreachable sources.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   relax([0,None,None],[(0,1,2),(1,2,3)]) -> [0,2,None]
#   relax([0,4,9],[(0,2,8),(1,2,1)]) -> [0,4,5]


