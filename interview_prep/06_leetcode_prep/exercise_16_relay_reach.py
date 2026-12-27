# 16 · Relay reach — Graphs and queues
# Breadth-first search groups unweighted graph vertices by minimum hop count.
# Study: https://cp-algorithms.com/graph/breadth-first-search.html
# Review: ../05_algorithms/exercise_12_distances.py
# From the project root: python grader.py 06 16
# Grading: Implement relay_reach(n, links, start, hops). Return the result without modifying the inputs.

# TODO 1 - Stations are numbered 0 through n minus 1. Build an undirected graph from pairs of
#   station IDs. Use the supplied valid start and nonnegative hop limit.


# TODO 2 - Return a sorted list of all stations at most that many hops away, including start
#   once. Handle cycles and isolated stations.
#   relay_reach(5,[(0,2),(2,1),(1,0),(2,3)],0,1) -> [0,1,2]
#   relay_reach(3,[],2,3) -> [2]


# TODO 3 - For links [(0,1),(1,2)] and four stations, check that three hops from 0 reach 2
#   but not 3. Confirm the start is always reachable.


# Next challenge: Find if Path Exists in Graph
# https://leetcode.com/problems/find-if-path-exists-in-graph/
# Use reachability to decide whether two particular vertices are connected.
