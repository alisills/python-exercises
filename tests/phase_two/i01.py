"""Behavior checks for modules and packages."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "math binding", lambda: m.math is s.math
        yield "distance", lambda: m.distance(3,4)==5 and m.distance(0,0)==0 and m.distance(-5,12)==13
    if number == 2:
        yield "direct import", lambda: m.median is s.statistics.median
        yield "median", lambda: s.unchanged(m.middle,[9,1,3],3) and m.middle([1,4])==2.5
        yield "empty", lambda: m.middle([]) is None
    if number == 3:
        yield "alias", lambda: m.codec is s.json
        yield "object", lambda: m.decode('{"a":2}')=={"a":2}
        yield "invalid", lambda: s.raises(ValueError,m.decode,"[]") and s.raises(ValueError,m.decode,"{")
    if number == 4:
        yield "binding", lambda: m.Counter is s.Counter
        yield "counts", lambda: isinstance(m.inventory([]),s.Counter) and m.inventory(["Tea","TEA",""])=={"tea":2,"":1}
    if number == 5:
        yield "multiple suffixes", lambda: m.report_name("logs/april.raw.csv")==s.Path("logs/april.raw.json")
        yield "path input", lambda: m.report_name(s.Path("temp"))==s.Path("temp.json")
    if number == 6:
        yield "main output", lambda: s.output(m.main)==["Report ready"]
        yield "direct run", lambda: s.direct(m)==["Report ready"]
        yield "silent import", lambda: s.import_output(m)==""
    if number == 7:
        yield "helper", lambda: s.origin(m.fee,"fees") and m.fee(4)==8
        yield "invoice", lambda: m.invoice(4)==11 and m.invoice(0)==3
    if number == 8:
        yield "package", lambda: s.origin(m.clean,"desk.labels") and m.clean(" X ")=="x"
        yield "badge", lambda: m.badge(" Jo ")=="[jo]" and m.badge("")=="[]"
    if number == 9:
        yield "public operation", lambda: s.package_api(m)
        yield "normalization", lambda: m.names([" A "," ","a"])==["a","a"] and m.names([])==[]
    if number == 10:
        yield "package", lambda: s.origin(m.build,"desk.report") and m.build([])=={"count":0,"unique":0}
        yield "report", lambda: s.json.loads(m.render(["Web"," web ",""]))=={"count":2,"unique":1}
        yield "silent import", lambda: s.import_output(m)==""
