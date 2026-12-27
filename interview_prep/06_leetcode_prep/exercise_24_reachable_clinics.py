# 24 · Reachable clinics — Weighted graphs
# Dijkstra's algorithm prioritizes the lowest known travel cost. All travel costs here are
#   positive.
# Study: https://cp-algorithms.com/graph/dijkstra.html
# Review: ../05_algorithms/exercise_19_relax.py
# From the project root: python grader.py 06 24
# Grading: Implement clinics(n, roads, start, budget). Return the result without modifying the inputs.

# TODO 1 - Clinics are numbered from 0 to n minus 1. Each directed road (a, b, minutes)
#   allows travel from a to b only. Start at a valid clinic with a nonnegative time budget.


# TODO 2 - Return sorted (clinic, shortest_time) tuples for clinics within budget, including
#   (start, 0). Sort by clinic ID. Ignore unreachable clinics.
#   clinics(4,[(0,1,9),(0,2,2),(2,1,3),(1,3,4)],0,5) -> [(0,0),(1,5),(2,2)]
#   clinics(2,[(1,0,1)],0,4) -> [(0,0)]


# TODO 3 - Check a network with one unreachable clinic and another where a cheaper indirect
#   road wins. For the fully reachable example, assert that the largest shortest time is 2.


# Next challenge: Network Delay Time
# https://leetcode.com/problems/network-delay-time/
# Use all shortest travel times to assess when an entire directed network receives a signal.
