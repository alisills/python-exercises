"""Check the learner's tests against single-case faults."""
from copy import deepcopy
import unittest

CASES = {
    1: [(3, 6), (0, 0)],
    2: [(" A B ", "A B"), (" ", "")],
    3: [(1, True), (0, False)],
    4: [([1,1], 2), ([], 0)],
    5: [("aba", ["a","b","a"]), ("", [])],
    6: [("ab", 0), ("bb", None)],
    7: [(9, False), (10, True)],
    8: [(99, True), (100, False)],
    9: [("07", 7), ("bad", ValueError)],
    10: [(None, TypeError), ("", 0)],
    11: [({"id":0}, 0), ({}, KeyError)],
    12: [("x:y", ("x","y")), ("x:", ("x",""))],
    13: [("aba", {"a","b"}), ("", set())],
    14: [("aba", {"a":2,"b":1}), ("", {})],
    15: [(-1, 9), (0, 10), (1, 11)],
    16: [(0, 0), (5, 5), (-1, ValueError), (6, ValueError)],
    17: [(["a","ab"], {"a":["a","ab"]}), ([], {})],
    18: [(0.5, "0.50"), (1, "1.00")],
    19: [("", ""), (None, "guest")],
    20: [("A,2", ("A",2)), ("A", ValueError), (None, TypeError)],
    21: [([2,3], {"sum":5,"count":2}), ([], {"sum":0,"count":0})],
    22: [(["","z","a"], ["z","a"]), ([""], [])],
    23: [(["ok","bad"], {"errors":[1]}), (["ok"], {"errors":[]})],
    24: [({}, KeyError), ({"size":0}, ValueError), ({"size":3}, 3)],
    25: [(["a","a"], {"counts":{"a":2}}), ([], {"counts":{}}), (None, TypeError)],
}


def run(module, number, fault):
    cases = CASES[number]
    seen = set()

    def target(value):
        for index, (argument, result) in enumerate(cases):
            if type(argument) is type(value) and argument == value:
                seen.add(index)
                if fault == index:
                    if isinstance(result, bool):
                        return not result
                    if isinstance(result, int):
                        return result + 1
                    if isinstance(result, type):
                        return None
                    if result is None or isinstance(result, str):
                        return "unexpected"
                    return type(result)() if result else None
                if isinstance(result, type):
                    raise result()
                return deepcopy(result)
        raise ValueError("Use only the inputs listed in this exercise")

    if number <= 3:
        try:
            module.check(target)
        except AssertionError:
            return fault in seen
        failed = False
    else:
        module.target = target
        suite = unittest.TestLoader().loadTestsFromModule(module)
        report = unittest.TestResult()
        suite.run(report)
        if (not report.testsRun or report.errors or report.skipped
                or report.expectedFailures or report.unexpectedSuccesses):
            return False
        failed = bool(report.failures)
    if fault is None:
        return not failed and len(seen) == len(cases)
    return failed and fault in seen


def checks(module, number):
    yield "expected behavior", lambda: run(module, number, None)
    for i, (arg, _) in enumerate(CASES[number]):
        yield f"detect incorrect target({arg!r})", lambda i=i: run(module, number, i)
