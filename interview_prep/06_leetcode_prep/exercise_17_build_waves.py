# 17 · Build waves — Topological sorting
# A dependency graph permits a task to start only after all its prerequisites are complete.
# Study: https://cp-algorithms.com/graph/topological-sort.html
# Review: ../05_algorithms/exercise_13_ready_tasks.py
# From the project root: python grader.py 06 17
# Grading: Implement build_waves(n, edges). Return the result without modifying the inputs.

# TODO 1 - Tasks are numbered from 0 to n minus 1. A distinct pair (a, b) requires a to
#   finish before b. Each round runs every currently eligible task.


# TODO 2 - Return a list of rounds, each a sorted list of task IDs. Return None if any cycle
#   prevents completion. No tasks gives [].
#   build_waves(4,[(0,2),(1,2),(2,3)]) -> [[0,1],[2],[3]]
#   build_waves(2,[(0,1),(1,0)]) -> None


# TODO 3 - Test a two-task cycle and a self-loop. Verify both return None. Check that zero
#   tasks returns [] and counts as a successful schedule.


# Next challenge: Course Schedule
# https://leetcode.com/problems/course-schedule/
# Turn the scheduling result into a completion decision and check the direction of each
#   dependency.
