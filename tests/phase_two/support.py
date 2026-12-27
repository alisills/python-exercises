"""Exercise fixtures and behavioral probes. No learner implementations."""
from collections import Counter, deque
from collections.abc import Callable, Iterable
from printed_lines import printed as output
import dataclasses
from enum import Enum
from functools import partial
import inspect
import json
import math
from pathlib import Path
import runpy
import statistics
import sys
from types import SimpleNamespace as NS
from typing import Optional, Union, TypeVar, get_type_hints as hints, is_typeddict
from unittest import TestCase
from unittest.mock import Mock


def raises(error, fn, *args, **kwargs):
    with TestCase().assertRaises(error):
        fn(*args, **kwargs)
    return True


def unchanged(fn, values, expected):
    before = values.copy()
    return fn(values) == expected and values == before


def direct(module):
    return output(lambda: runpy.run_path(module.__file__, run_name="__main__"))


def import_output(module):
    return module.__grader_import_output__


def origin(fn, name):
    return fn.__module__ == name and inspect.isfunction(fn)


def package_api(module):
    return (origin(module.names, "desk.summary")
            and sys.modules["desk"].names is module.names)


def devices(m):
    a, b = m.Device("A", "East"), m.Device("B", "West")
    return (a.name, a.room, b.name, b.room) == ("A", "East", "B", "West")


def moves(m):
    item = m.Device("x", "A")
    item.move("B")
    return item.move("C") == "B" and item.room == "C"


def counter(m):
    obj = m.Counter(5)
    return obj.increment(2) == 7 and obj.increment() == 8 and obj.value == 8


def playlists(m):
    a, b = m.Playlist(), m.Playlist()
    a.add("x")
    a.add("x")
    return a.tracks == ["x", "x"] and b.tracks == []


def roster(m):
    obj = m.Roster()
    obj.add("Jo")
    old = obj.members
    obj.add("Lee")
    return old == ("Jo",) and obj.members == ("Jo", "Lee")


def reading(m):
    item = m.Reading(8)
    previous = m.Reading.unit
    try:
        m.Reading.unit = "s"
        return item.display() == "8 s"
    finally:
        m.Reading.unit = previous


def line(m):
    item = m.Line(4, 3)
    assert item.total == 12, "Check the initial cost."
    item.quantity = 2
    return item.total == 8


def gauge(m):
    obj = m.Gauge(20)
    obj.value = 100
    raises(ValueError, setattr, obj, "value", 101)
    return obj.value == 100


def label(m):
    obj = m.Label.from_text("South:12")
    return (isinstance(vars(m.Label)["from_text"], classmethod)
            and isinstance(obj, m.Label) and (obj.name, obj.number) == ("South", 12))


def teams(m):
    a, b = m.Team("A"), m.Team("B")
    a.members.append("Jo")
    return b.members == [] and a.members == ["Jo"]


def position(m):
    p = m.Position(1, 2)
    return p.shifted(3, -1) == m.Position(4, 1) and p == m.Position(1, 2)


def missing():
    raise FileNotFoundError


def summary(m):
    reader = Mock(side_effect=[["one", " ", "two"], []])
    service = m.Summary(reader)
    reader.assert_not_called()
    return service.count() == 2 and service.count() == 0 and reader.call_count == 2


def queue(m):
    a, b = m.Queue(), m.Queue()
    a.add("A")
    a.add("B")
    return (a.take() == "A" and a.report() == {"waiting": 1, "served": 1}
            and b.report() == {"waiting": 0, "served": 0} and a.take() == "B")


def queue_errors(m):
    q = m.Queue()
    q.add("A")
    raises(ValueError, q.add, "A")
    raises(ValueError, q.add, "  ")
    q.take()
    q.add("A")
    return q.report() == {"waiting": 1, "served": 1}


def typed(fn, *types):
    annotations = hints(fn)
    keys = [*inspect.signature(fn).parameters, "return"]
    return tuple(annotations.get(k) for k in keys) == types


def alias(t):
    return getattr(t, "__value__", t)


def entry(cls):
    return (is_typeddict(cls) and cls.__required_keys__ == {"source", "count"}
            and cls.__optional_keys__ == {"note"}
            and hints(cls) == {"source": str, "count": int, "note": str})


def generic_last(fn):
    t = hints(fn)["return"]
    return isinstance(t, TypeVar) and typed(fn, list[t], t)


def holder(cls):
    params = cls.__parameters__
    return (len(params) == 1 and hints(cls)["value"] is params[0]
            and hints(cls.get)["return"] is params[0])


def event_feed(m):
    row = {"source": "A", "message": "ok"}
    return (m.summarize([row, row]) == {"A": 2} and m.summarize([]) == {}
            and raises(ValueError, m.summarize, [{"source": "bad"}])
            and raises(ValueError, m.summarize, [dict(row, message=4)]))


def predicate(m):
    seen = []
    result = m.keep([2, 0, 2], lambda x: seen.append(x) or x > 0)
    return result == [2, 2] and seen == [2, 0, 2]


def stable(m):
    names = ["bb", "z", "aa"]
    return m.ordered(names, len) == ["z", "bb", "aa"] and names == ["bb", "z", "aa"]


def progress(m):
    events = []
    result = m.transform(["4", "6"], lambda x: events.append(x) or int(x), events.append)
    return result == [4, 6] and events == ["4", 1, "6", 2]


def progress_error(m):
    log = []
    return raises(ValueError, m.transform, ["2", "x"], int, log.append) and log == [1]


def ranges(m):
    a, b = m.between(1, 3), m.between(5, 9)
    return [a(1), a(3), a(2), b(2), b(7), a(4)] == [True, True, True, False, True, False]


def sequences(m):
    a, b = m.sequence(4), m.sequence(8)
    return (a(), b(), a(), b()) == (4, 8, 5, 9)


def wrapper(m):
    def greet(name, *, end):
        """Greeting."""
        return f" {name}{end} "
    fn = m.trimmed(greet)
    return fn("A", end="!") == "A!" and fn.__name__ == "greet" and fn.__doc__ == greet.__doc__


def recording(m):
    log = []
    @m.record(log)
    def observed(x, *, y):
        assert log and log[-1] == "observed"
        return x + y
    return observed(1, y=3) == 4 and observed(2, y=3) == 5 and log == ["observed"] * 2


def record_error(m):
    log = []
    return raises(FileNotFoundError, m.record(log)(missing)) and log == ["missing"]


def dispatch(m):
    unused = Mock()
    return m.dispatch({"a": unused, "b": str}, "b", 3) == "3" and not unused.called


def pipeline(m):
    sent = []
    return m.review([3, 0, 2], bool, str, sent.append) == 2 and sent == ["3", "2"]


def bounded(fn, *args):
    def source():
        yield 0
        yield 2
        yield 3
        raise AssertionError("Read past the requested prefix")
    return list(fn(source(), *args)) == [0, 2, 3]

