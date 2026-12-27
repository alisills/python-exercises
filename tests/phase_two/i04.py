"""Behavior checks for advanced functions."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "selection", lambda: m.select("upper")("Hi")=="HI" and m.select("lower")("Hi")=="hi"
        yield "unknown", lambda: s.raises(ValueError,m.select,"x")
    if number == 2:
        yield "option", lambda: m.format_name(" Jo ")=="Jo" and m.format_name(" Jo ",uppercase=True)=="JO"
        yield "positional", lambda: s.raises(TypeError,m.format_name,"Jo",True)
    if number == 3:
        yield "numbers", lambda: m.span(6,2,10)==8 and m.span(-3,2)==5
        yield "short", lambda: m.span()==0 and m.span(4)==0
    if number == 4:
        yield "fields", lambda: m.event("A",code=0,ok=False,note=None)=={"source":"A","code":0,"ok":False,"note":None}
        yield "empty", lambda: m.event("B")=={"source":"B"}
    if number == 5:
        yield "order", lambda: s.predicate(m)
        yield "empty", lambda: m.keep([],bool)==[]
    if number == 6:
        yield "ties", lambda: s.stable(m)
        yield "alternate key", lambda: m.ordered(["b","A"],str.lower)==["A","b"]
    if number == 7:
        yield "ordering", lambda: s.progress(m)
        yield "exception", lambda: s.progress_error(m)
    if number == 8:
        yield "independent", lambda: s.ranges(m)
        yield "endpoints", lambda: m.between(2,2)(2) is True and m.between(2,2)(1) is False
    if number == 9:
        yield "state", lambda: s.sequences(m)
        yield "negative", lambda: m.sequence(-2)()==-2
    if number == 10:
        yield "partial", lambda: isinstance(m.scale(3),s.partial) and m.scale(3)(4)==12
        yield "factor", lambda: m.scale(0)(8)==0 and m.scale(-2)(3)==-6
    if number == 11:
        yield "order", lambda: m.chain([str.strip,len])(" Hi ")==2
        yield "identity", lambda: m.chain([])("Jo")=="Jo"
    if number == 12:
        yield "forwarding", lambda: s.wrapper(m)
        yield "result", lambda: m.trimmed(str.upper)(" b ")=="B"
    if number == 13:
        yield "success", lambda: s.recording(m)
        yield "failure", lambda: s.record_error(m)
    if number == 14:
        yield "selection", lambda: s.dispatch(m)
        yield "missing", lambda: s.raises(KeyError,m.dispatch,{},"absent",0)
    if number == 15:
        yield "pipeline", lambda: s.pipeline(m)
        yield "empty", lambda: m.review([],bool,str,s.missing)==0
        yield "errors", lambda: s.raises(ValueError,m.review,["bad"],bool,int,print)
