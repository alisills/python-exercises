# Breadth-first search
# A queue processes earlier discoveries first. Visit each vertex once to handle cycles.
# Study: https://cp-algorithms.com/graph/breadth-first-search.html
# From the project root: python grader.py 05 12
# Grading: Implement distances(graph, start). Keep the inputs unchanged.

# TODO 1 - Read a dictionary of integer vertices to lists of outgoing neighbors. All vertices
#   have entries. Start at the supplied vertex with distance zero.


# TODO 2 - Return a dictionary of minimum edge counts from start, omitting unreachable
#   vertices.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   distances({0:[1,2],1:[2],2:[0],3:[]},0) -> {0:0,1:1,2:1}
#   distances({2:[]},2) -> {2:0}


