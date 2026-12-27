"""Fixed input/output checks for original interview preparation exercises."""
from copy import deepcopy
from types import SimpleNamespace


def chain(values):
    head = None
    for value in reversed(values):
        head = SimpleNamespace(val=value, next=head)
    return head


def tree(description):
    if description is None:
        return None
    value, left, right = description
    return SimpleNamespace(val=value, left=tree(left), right=tree(right))


def verify(module, name, args, expected, number):
    if number == 11:
        args = (chain(args[0]),)
    elif number in (13, 14):
        args = (tree(args[0]), *args[1:])
    original = deepcopy(args)
    actual = getattr(module, name)(*args)
    if number == 3:
        expected, slots = expected
        if args[0] != slots:
            raise AssertionError(f"Expected the original playlist to contain {slots!r}")
    elif args != original:
        raise AssertionError("Keep the original inputs unchanged.")
    if type(actual) is not type(expected) or actual != expected:
        raise AssertionError(f"Expected {expected!r}, got {actual!r}")
    return True


def checks(module, number):
    name, cases = cases_for(number)
    for args, expected in cases:
        yield f"{name}{args!r}", lambda a=args, e=expected: verify(module, name, a, e, number)


def cases_for(number):
    if number == 1:
        return "repeat_visitors", [
            ((["Jo","Bo","Bo","Jo","Bo"],), ["Bo","Jo"]),
            (([],), []),
            ((["A","a","A"],), ["A"]),
            ((["x","y"],), []),
        ]
    if number == 2:
        return "missing_tiles", [
            (("aba","baaca"), "ca"),
            (("","zz"), "zz"),
            (("abc","ca"), ""),
            (("a",""), ""),
            (("aab","aba"), ""),
            (("aab","abb"), "b"),
        ]
    if number == 3:
        return "repair_playlist", [
            ((["SKIP","B","SKIP","A"],), (2,["B","A","FREE","FREE"])),
            (([],), (0,[])),
            ((["A","A"],), (0,["A","A"])),
            ((["SKIP","SKIP"],), (2,["FREE","FREE"])),
            ((["x","SKIP","x"],), (1,["x","x","FREE"])),
        ]
    if number == 4:
        return "meter_changes", [
            (([3,-1,4,2],[(0,2),(1,4),(2,2)]), [2,5,0]),
            (([],[(0,0)]), [0]),
            (([1,2],[]), []),
            (([-2,4],[(0,2),(0,2)]), [2,2]),
            (([3,-1,4],[(0,3),(2,3)]), [6,4]),
        ]
    if number == 5:
        return "quiet_shifts", [
            (([2,1,3,0],2,3), [0,2]),
            (([1,1,1],2,2), [0,1]),
            (([],1,3), []),
            (([5],2,6), []),
            (([2,4,0],2,4), [1]),
        ]
    if number == 6:
        return "packing_error", [
            ((["+A","+B","-A","-B"],), 2),
            ((["+A","+B","-B","-A"],), -1),
            ((["-A"],), 0),
            ((["+B"],), 1),
            (([],), -1),
            ((["+A","-A","+B"],), 3),
        ]
    if number == 7:
        return "previous_peak", [
            (([4,2,2,5,1],), [-1,0,0,-1,3]),
            (([3,3],), [-1,-1]),
            (([],), []),
            (([5,4,3],), [-1,0,1]),
            (([4,4,2],), [-1,-1,1]),
        ]
    if number == 8:
        return "price_counts", [
            (([2,4,4,9],[4,1,10,3]), [3,0,4,1]),
            (([],[5]), [0]),
            (([2,3],[]), []),
            (([0,0],[0]), [2]),
            (([2,4,9],[1,4,10]), [0,2,3]),
        ]
    if number == 9:
        return "studio_breaks", [
            (([(6,8),(1,4),(2,3),(8,9)],), [(4,6)]),
            (([],), []),
            (([(1,8),(2,4),(5,7)],), []),
            (([(1,2),(4,5),(7,9)],), [(2,4),(5,7)]),
            (([(1,2),(2,3)],), []),
        ]
    if number == 10:
        return "unassigned", [
            (([8,2,5],[5,3]), [8]),
            (([4,2,3],[4]), [3,4]),
            (([],[1]), []),
            (([2,2,2],[2,2]), [2]),
            (([6,1],[]), [1,6]),
        ]
    if number == 11:
        return "relay_split", [
            ((["A","B","C","D"],), ("B","C")),
            (([1,2,3,4,5],), (2,4)),
            (([7],), None),
            (([],), None),
            (([2,3],), (2,3)),
            (([1,2,3],), (1,3)),
        ]
    if number == 12:
        return "print_schedule", [
            (([4,2,1,3],2), [0,0,2,3]),
            (([],1), []),
            (([3,2,1],1), [0,3,5]),
            (([2,2,1],3), [0,0,0]),
        ]
    if number == 13:
        return "floor_budgets", [
            (((5,(2,None,(3,None,None)),(7,None,None)),), [5,9,3]),
            ((None,), []),
            (((-2,None,None),), [-2]),
            (((0,(1,None,None),(-1,None,None)),), [0,0]),
        ]
    if number == 14:
        return "shelf_neighbors", [
            (((5,(2,None,None),(9,None,None)),5), (2,9)),
            (((5,None,None),8), (5,None)),
            ((None,2), (None,None)),
            (((5,(2,None,None),None),1), (None,2)),
        ]
    if number == 15:
        return "fence_length", [
            ((["XX.","X.X"],0,0), 8),
            ((["X"],0,0), 4),
            ((["X."],0,1), 0),
            ((["XX","XX"],1,1), 8),
            ((["X.",".X"],0,0), 4),
        ]
    if number == 16:
        return "relay_reach", [
            ((5,[(0,2),(2,1),(1,0),(2,3)],0,1), [0,1,2]),
            ((3,[],2,3), [2]),
            ((2,[(0,1)],0,0), [0]),
            ((3,[(1,0),(2,1)],0,2), [0,1,2]),
            ((4,[(0,1),(1,2)],0,3), [0,1,2]),
        ]
    if number == 17:
        return "build_waves", [
            ((4,[(0,2),(1,2),(2,3)]), [[0,1],[2],[3]]),
            ((2,[(0,1),(1,0)]), None),
            ((0,[]), []),
            ((3,[(1,1)]), None),
        ]
    if number == 18:
        return "catalog_updates", [
            (([("add","cart"),("word","car"),("prefix","car")],), [0,1]),
            (([("add","a"),("add","ab"),("word","a"),("prefix","a")],), [1,2]),
            (([],), []),
            (([("word","x"),("add","x"),("add","x"),("word","x"),("prefix","z")],), [0,2,0]),
        ]
    if number == 19:
        return "bundles", [
            (([2,3,2,5],5), [(0,1),(1,2),(3,)]),
            (([1,1],1), [(0,),(1,)]),
            (([],0), [()]),
            (([2],3), []),
        ]
    if number == 20:
        return "energy", [
            (([2,9,8,1,3],), 6),
            (([5],), 5),
            (([],), 0),
            (([1,2,3],), 6),
            (([2,1,5,7,3],), 6),
        ]
    if number == 21:
        return "harvest", [
            (([[2,1,8],[5,None,1],[1,1,2]],), 14),
            (([[0]],), 0),
            (([[1,None],[None,2]],), None),
            (([[None]],), None),
            (([[1,0],[5,2]],), 8),
            (([[1,2],[3,None]],), None),
        ]
    if number == 22:
        return "switch_changes", [
            ((10,5), [0,1,2,3]),
            ((8,8), []),
            ((0,16), [4]),
            ((7,4), [0,1]),
            ((0,13), [0,2,3]),
            ((13,13), []),
        ]
    if number == 23:
        return "shared_blocks", [
            (("AAAA","AAAAAAAA"), 3),
            (("ABAB","ABABAB"), 1),
            (("AB","BA"), 0),
            (("ABC","ABC"), 1),
            (("ABAB","ABAC"), 0),
        ]
    if number == 24:
        return "clinics", [
            ((4,[(0,1,9),(0,2,2),(2,1,3),(1,3,4)],0,5), [(0,0),(1,5),(2,2)]),
            ((2,[(1,0,1)],0,4), [(0,0)]),
            ((1,[],0,0), [(0,0)]),
            ((3,[(0,1,2),(0,1,1),(1,2,1)],0,2), [(0,0),(1,1),(2,2)]),
        ]
    raise ValueError(f"Unknown prep exercise {number}")
