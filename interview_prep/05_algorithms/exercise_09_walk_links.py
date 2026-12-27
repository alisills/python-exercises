# Pointers and links
# A list can model a chain by storing the next position instead of the next object. None
#   marks its end.
# Study: https://visualgo.net/en/list
# From the project root: python grader.py 05 09
# Grading: Implement walk_links(links, start). Keep the inputs unchanged.

# TODO 1 - Begin at a valid index or None. Each list entry is the next index or None. There
#   are no cycles.


# TODO 2 - Return visited indices in order. Stop at None, even if some positions remain
#   unvisited.


# TODO 3 - Write local assertions for both examples. Place them under a main guard.
#   walk_links([2,None,1],0) -> [0,2,1]
#   walk_links([],None) -> []


