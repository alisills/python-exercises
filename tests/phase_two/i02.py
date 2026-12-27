"""Behavior checks for object-oriented programming."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "instances", lambda: isinstance(m.desk,m.Device) and isinstance(m.lab,m.Device)
        yield "identity", lambda: m.desk is not m.lab
    if number == 2:
        yield "attributes", lambda: m.Device("A","East").room=="East"
        yield "independence", lambda: s.devices(m)
    if number == 3:
        yield "label", lambda: m.Device("A","East").label()=="A (East)"
        yield "second instance", lambda: m.Device("B","West").label()=="B (West)"
    if number == 4:
        yield "old room", lambda: m.Device("x","A").move("B")=="A"
        yield "stored room", lambda: s.moves(m)
    if number == 5:
        yield "default", lambda: m.Counter().increment()==1
        yield "steps", lambda: s.counter(m)
    if number == 6:
        yield "empty", lambda: m.Playlist().tracks==[]
        yield "isolation", lambda: s.playlists(m)
    if number == 7:
        yield "property", lambda: isinstance(m.Roster.members,property) and m.Roster.members.fset is None
        yield "snapshot", lambda: s.roster(m)
    if number == 8:
        yield "unit", lambda: m.Reading.unit=="ms" and m.Reading(8).display()=="8 ms"
        yield "shared configuration", lambda: s.reading(m)
    if number == 9:
        yield "endpoints", lambda: m.Limit(1).value==1 and m.Limit(10).value==10
        yield "invalid", lambda: s.raises(ValueError,m.Limit,0) and s.raises(ValueError,m.Limit,11)
    if number == 10:
        yield "property", lambda: isinstance(m.Line.total,property) and m.Line.total.fset is None
        yield "recalculation", lambda: s.line(m)
    if number == 11:
        yield "constructor", lambda: s.raises(ValueError,m.Gauge,-1)
        yield "updates", lambda: s.gauge(m)
    if number == 12:
        yield "constructor", lambda: s.label(m)
        yield "errors", lambda: s.raises(ValueError,m.Label.from_text,"x") and s.raises(ValueError,m.Label.from_text,"a:x")
    if number == 13:
        yield "static method", lambda: isinstance(vars(m.Ticket)["valid"],staticmethod)
        yield "codes", lambda: [m.Ticket.valid(x) for x in ("T042","T42","t042","TABC","T１２３")]==[True,False,False,False,False]
    if number == 14:
        yield "string", lambda: str(m.Ticket(7,"Review"))=="#7 Review"
        yield "multiword title", lambda: str(m.Ticket(10,"New task"))=="#10 New task"
    if number == 15:
        yield "equal", lambda: m.Point(2,3)==m.Point(2,3)
        yield "different", lambda: m.Point(2,3)!=m.Point(3,2) and m.Point(2,3)!=(2,3)
    if number == 16:
        yield "fields", lambda: s.dataclasses.is_dataclass(m.Event) and m.Event("a","ok").priority==1
        yield "comparison", lambda: m.Event("a","ok")==m.Event("a","ok",1) and m.Event("a","ok")!=m.Event("a","ok",2)
    if number == 17:
        yield "dataclass", lambda: s.dataclasses.is_dataclass(m.Team) and m.Team("T",["Bo"]).members==["Bo"]
        yield "factory", lambda: s.teams(m)
    if number == 18:
        yield "immutable", lambda: s.dataclasses.is_dataclass(m.Position) and s.raises(AttributeError,setattr,m.Position(1,2),"x",5)
        yield "shift", lambda: s.position(m)
    if number == 19:
        yield "members", lambda: issubclass(m.State,s.Enum) and {e.name:e.value for e in m.State}=={"OPEN":"open","ACTIVE":"active","CLOSED":"closed"}
        yield "parse", lambda: m.parse_state(" Active ") is m.State.ACTIVE and s.raises(ValueError,m.parse_state,"other")
    if number == 20:
        yield "total", lambda: m.Cart([m.Item(4,2),m.Item(3,1)]).total()==11
        yield "delegation", lambda: m.Cart([]).total()==0 and m.Cart([s.NS(cost=lambda:8)]).total()==8
    if number == 21:
        yield "inheritance", lambda: issubclass(m.Admin,m.User) and m.Admin("Jo").name=="Jo"
        yield "roles", lambda: m.User("Bo").role()=="member" and m.Admin("Jo").role()=="admin"
    if number == 22:
        yield "abstract", lambda: s.inspect.isabstract(m.Formatter) and s.raises(TypeError,m.Formatter)
        yield "concrete", lambda: issubclass(m.Upper,m.Formatter) and m.Upper().format("Hi")=="HI"
    if number == 23:
        yield "prefix", lambda: m.render([m.Prefix("a"),m.Prefix("b")],"!") == ["a!","b!"]
        yield "substitute", lambda: m.render([s.NS(format=str.upper)],"ok")==["OK"] and m.render([],"x")==[]
    if number == 24:
        yield "fresh input", lambda: s.summary(m)
        yield "errors", lambda: s.raises(FileNotFoundError,lambda:m.Summary(s.missing).count())
    if number == 25:
        yield "service", lambda: s.queue(m)
        yield "validation", lambda: s.queue_errors(m)
        yield "empty", lambda: m.Queue().take() is None
