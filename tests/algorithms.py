"""Behavior checks for the algorithms course."""
from copy import deepcopy


def verify(module, name, args, expected):
    original = deepcopy(args)
    actual = getattr(module, name)(*args)
    if name == "compact":
        count, prefix = expected
        if len(args[0]) != len(original[0]) or args[0][:count] != prefix:
            raise AssertionError(f"Keep the length and write {prefix!r} at the front.")
        expected = count
    elif args != original:
        raise AssertionError("Keep the original inputs unchanged.")
    if type(actual) is not type(expected) or actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")
    return True


def checks(module, number):
    name, cases = cases_for(number)
    for args, expected in cases:
        yield f"{name}{args!r}", lambda a=args, e=expected: verify(module, name, a, e)


def cases_for(number):
    if number == 1:
        return "first_scan", [
            (([9,4,4],4), (1,2)),
            (([],8), (-1,0)),
            (([2,7],3), (-1,2)),
            (([5],5), (0,1)),
        ]
    if number == 2:
        return "tally", [
            ((["a","B","a"],), {"a":2,"B":1}),
            (([],), {}),
            ((["a","A"],), {"a":1,"A":1}),
        ]
    if number == 3:
        return "compact", [
            (([None,4,None,0],), (2,[4,0])),
            (([],), (0,[])),
            (([None],), (0,[])),
            (([2,1],), (2,[2,1])),
        ]
    if number == 4:
        return "prefix_totals", [
            (([4,-1,2],), [0,4,3,5]),
            (([],), [0]),
            (([-3,3],), [0,-3,0]),
        ]
    if number == 5:
        return "pair_totals", [
            (([1,4,2,5],), [5,6,7]),
            (([9],), []),
            (([-2,0],), [-2]),
            (([],), []),
        ]
    if number == 6:
        return "stack_depth", [
            (("++-+",), 2),
            (("+-",), 1),
            (("-+",), -1),
            (("",), 0),
        ]
    if number == 7:
        return "locate", [
            (([2,6,9,14],9), 2),
            (([2,6],4), -1),
            (([],2), -1),
            (([3],3), 0),
        ]
    if number == 8:
        return "book_rooms", [
            (([(0,8),(1,3),(3,5)],), 2),
            (([],), 0),
            (([(1,2),(1,2)],), 1),
            (([(3,6),(1,3),(6,7)],), 3),
        ]
    if number == 9:
        return "walk_links", [
            (([2,None,1],0), [0,2,1]),
            (([],None), []),
            (([None,0],1), [1,0]),
        ]
    if number == 10:
        return "dispatch_order", [
            (([(3,"Z"),(1,"B"),(1,"A")],), ["A","B","Z"]),
            (([],), []),
            (([(2,"A"),(2,"A")],), ["A","A"]),
        ]
    if number == 11:
        return "leaf_values", [
            (((4,(1,None,None),(7,None,None)),), [1,7]),
            ((None,), []),
            (((2,None,None),), [2]),
            (((1,None,(2,None,None)),), [2]),
        ]
    if number == 12:
        return "distances", [
            (({0:[1,2],1:[2],2:[0],3:[]},0), {0:0,1:1,2:1}),
            (({2:[]},2), {2:0}),
            (({0:[1],1:[2],2:[]},0), {0:0,1:1,2:2}),
        ]
    if number == 13:
        return "ready_tasks", [
            ((4,[(0,2),(1,2)]), [0,1,3]),
            ((2,[(0,1),(1,0)]), []),
            ((0,[]), []),
        ]
    if number == 14:
        return "prefix_nodes", [
            ((["cat","car","cat"],), 4),
            (([],), 0),
            ((["a","ab","b"],), 3),
        ]
    if number == 15:
        return "routes", [
            ((2,), ["LL","LR","RL"]),
            ((0,), [""]),
            ((1,), ["L","R"]),
            ((3,), ["LLL","LLR","LRL","RLL","RLR"]),
        ]
    if number == 16:
        return "journeys", [
            ((3,), 3),
            ((0,), 1),
            ((1,), 1),
            ((5,), 8),
            ((30,), 1346269),
        ]
    if number == 17:
        return "binary_digits", [
            ((6,), [0,1,1]),
            ((0,), [0]),
            ((9,), [1,0,0,1]),
        ]
    if number == 18:
        return "shared_unit", [
            ((18,12), 6),
            ((7,3), 1),
            ((4,4), 4),
            ((6,18), 6),
        ]
    if number == 19:
        return "relax", [
            (([0,None,None],[(0,1,2),(1,2,3)]), [0,2,None]),
            (([0,4,9],[(0,2,8),(1,2,1)]), [0,4,5]),
            (([0],[]), [0]),
        ]
    raise ValueError(f"Unknown algorithms exercise {number}")
