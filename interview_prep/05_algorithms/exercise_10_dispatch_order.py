# Heap priorities
# A heap exposes the smallest priority without sorting the full collection after every
#   removal.
# Study: https://docs.python.org/3.12/library/heapq.html
# From the project root: python grader.py 05 10
# Grading: Implement dispatch_order(jobs). Keep the inputs unchanged.

# TODO 1 - Read (priority, name) pairs. Use heapq to process smaller integer priorities
#   first. Break ties by alphabetical name.


# TODO 2 - Return just the job names in dispatch order. Preserve repeated jobs.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   dispatch_order([(3,"Z"),(1,"B"),(1,"A")]) -> ["A","B","Z"]
#   dispatch_order([]) -> []


