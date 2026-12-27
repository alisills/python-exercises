"""Behavior checks for iterators and generators."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "example", lambda: m.first(iter([0,2]))==0
        yield "boundary", lambda: m.first(iter([]))==None
    if number == 2:
        yield "example", lambda: m.take(iter([4]),2)==[4]
        yield "boundary", lambda: m.take(iter([3]),0)==[]
        yield "early", lambda: s.bounded(m.take,3)
    if number == 3:
        yield "example", lambda: list(m.countdown(3))==[3,2,1]
        yield "boundary", lambda: list(m.countdown(-1))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.countdown)
    if number == 4:
        yield "example", lambda: list(m.squares(iter([-2,2,0])))==[4,4,0]
        yield "boundary", lambda: list(m.squares(iter([])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.squares)
    if number == 5:
        yield "example", lambda: list(m.clean(iter([" a "," ","b"])))==["a","b"]
        yield "boundary", lambda: list(m.clean(iter([" "])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.clean)
    if number == 6:
        yield "example", lambda: list(m.numbered(iter(["","x"])))==[(1,""),(2,"x")]
        yield "boundary", lambda: list(m.numbered(iter([])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.numbered)
    if number == 7:
        yield "example", lambda: list(m.balances(iter([2,-4]),1))==[3,-1]
        yield "boundary", lambda: list(m.balances(iter([]),9))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.balances)
    if number == 8:
        yield "example", lambda: list(m.flatten(iter([[1],[],[2,3]])))==[1,2,3]
        yield "boundary", lambda: list(m.flatten(iter([[[1]]])))==[[1]]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.flatten)
    if number == 9:
        yield "example", lambda: list(m.pairs(iter([1,3,2])))==[(1,3),(3,2)]
        yield "boundary", lambda: list(m.pairs(iter([1])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.pairs)
    if number == 10:
        yield "example", lambda: list(m.unique(iter(["A","a","A"])))==["A","a"]
        yield "boundary", lambda: list(m.unique(iter([])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.unique)
    if number == 11:
        yield "example", lambda: list(m.before(iter([1,0,2]),0))==[1]
        yield "boundary", lambda: list(m.before(iter([1]),2))==[1]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.before)
    if number == 12:
        yield "example", lambda: list(m.chunks(iter([1,2,3]),2))==[[1,2],[3]]
        yield "boundary", lambda: list(m.chunks(iter([1,2]),2))==[[1,2]]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.chunks)
    if number == 13:
        yield "example", lambda: list(m.peaks(iter([-3,-4,-3,-1])))==[-3,-1]
        yield "boundary", lambda: list(m.peaks(iter([])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.peaks)
    if number == 14:
        yield "example", lambda: list(m.windows(iter([1,2,3,4])))==[(1,2,3),(2,3,4)]
        yield "boundary", lambda: list(m.windows(iter([1,2])))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.windows)
    if number == 15:
        yield "example", lambda: list(m.matches(iter([0,2,3]),bool,1))==[2]
        yield "boundary", lambda: list(m.matches(iter([1]),bool,0))==[]
        yield "generator", lambda: s.inspect.isgeneratorfunction(m.matches)
        yield "early", lambda: s.bounded(m.matches, lambda x: True,3)
