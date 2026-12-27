"""Behavior checks for type hints and generics."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "annotations", lambda: s.typed(m.length,str,int)
        yield "length", lambda: m.length("a b")==3 and m.length("")==0
    if number == 2:
        yield "annotations", lambda: s.typed(m.eligible,int,bool)
        yield "boundary", lambda: m.eligible(17) is False and m.eligible(18) is True
    if number == 3:
        yield "annotations", lambda: s.typed(m.squares,list[int],list[int])
        yield "values", lambda: s.unchanged(m.squares,[-2,3],[4,9]) and m.squares([])==[]
    if number == 4:
        yield "annotations", lambda: s.typed(m.pair,str,int,tuple[str,int])
        yield "order", lambda: m.pair("red",3)==("red",3) and m.pair("",0)==("",0)
    if number == 5:
        yield "annotations", lambda: s.typed(m.sizes,dict[str,list[str]],dict[str,int])
        yield "counts", lambda: m.sizes({"A":["x","x"],"B":[]})=={"A":2,"B":0}
    if number == 6:
        yield "annotations", lambda: s.typed(m.position,list[str],str,s.Optional[int])
        yield "search", lambda: m.position(["a","a"],"a")==0 and m.position([],"x") is None
    if number == 7:
        yield "annotations", lambda: s.typed(m.label,s.Union[int,str],str)
        yield "results", lambda: m.label(7)=="ID-7" and m.label("007")=="ID-007"
    if number == 8:
        yield "alias", lambda: s.alias(m.Coordinate)==tuple[int,int]
        yield "signature", lambda: s.typed(m.swap,m.Coordinate,m.Coordinate)
        yield "values", lambda: m.swap((2,5))==(5,2)
    if number == 9:
        yield "fields", lambda: s.entry(m.Entry)
        yield "function", lambda: s.typed(m.describe,m.Entry,str) and m.describe({"source":"web","count":2})=="web:2"
    if number == 10:
        yield "annotations", lambda: s.typed(m.total,s.Iterable[int],int)
        yield "one pass", lambda: m.total(iter([3,4]))==7 and m.total(iter([]))==0
    if number == 11:
        yield "annotations", lambda: s.typed(m.apply,str,s.Callable[[str],str],str)
        yield "transform", lambda: m.apply("hi",str.upper)=="HI" and m.apply(" ok ",str.strip)=="ok"
    if number == 12:
        yield "type link", lambda: s.generic_last(m.last)
        yield "values", lambda: m.last([1,2])==2 and m.last(["a"])=="a" and s.raises(IndexError,m.last,[])
    if number == 13:
        yield "type link", lambda: s.holder(m.Holder)
        yield "contents", lambda: m.Holder[int](7).get()==7 and m.Holder[str]("x").get()=="x"
    if number == 14:
        yield "protocol", lambda: getattr(m.Reader,"_is_protocol",False) and s.hints(m.Reader.read)["return"] is str
        yield "signature", lambda: s.typed(m.lines,m.Reader,int)
        yield "reader", lambda: m.lines(s.NS(read=lambda:"a\nb\n"))==2 and m.lines(s.NS(read=lambda:""))==0
    if number == 15:
        yield "event type", lambda: s.is_typeddict(m.Event) and s.hints(m.Event)=={"source":str,"message":str} and m.Event.__required_keys__=={"source","message"}
        yield "signature", lambda: s.typed(m.summarize,list[m.Event],dict[str,int])
        yield "records", lambda: s.event_feed(m)
