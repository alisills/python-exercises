"""Behavior checks for regular expressions."""
from . import support as s


def checks(m, number):
    if number == 1:
        yield "case 1", lambda: m.has_cat("scatter") is True
        yield "case 2", lambda: m.has_cat("CAT") is False
    if number == 2:
        yield "case 1", lambda: m.valid("AB012") is True
        yield "case 2", lambda: m.valid("xAB012") is False
    if number == 3:
        yield "case 1", lambda: m.number("a02b3")=="02"
        yield "case 2", lambda: m.number("abc") is None
    if number == 4:
        yield "case 1", lambda: m.numbers("01 3.4")==["01","3","4"]
        yield "case 2", lambda: m.numbers("１２")==[]
    if number == 5:
        yield "case 1", lambda: m.alerts("Alert! alert")==2
        yield "case 2", lambda: m.alerts("alerts alert_1")==0
    if number == 6:
        yield "case 1", lambda: m.fields("a, b,,c ")==["a","b","c"]
        yield "case 2", lambda: m.fields(", ")==[]
    if number == 7:
        yield "case 1", lambda: m.normalize(" a   b ")=="a b"
        yield "case 2", lambda: m.normalize(" ")==""
    if number == 8:
        yield "case 1", lambda: m.version("10.03") is True
        yield "case 2", lambda: m.version("1x2") is False
    if number == 9:
        yield "case 1", lambda: m.ticket("ID-04")=="04"
        yield "case 2", lambda: m.ticket("78")=="78"
        yield "case 3", lambda: m.ticket("x78") is None
    if number == 10:
        yield "case 1", lambda: m.person("Lee,Jo")=="Jo Lee"
        yield "case 2", lambda: m.person("Li,3") is None
    if number == 11:
        yield "case 1", lambda: m.tags("[a][b c]")==["a","b c"]
        yield "case 2", lambda: m.tags("[]x")==[]
    if number == 12:
        yield "case 1", lambda: m.mask("x12345 123")=="x* 123"
        yield "case 2", lambda: m.mask("0123")=="*"
    if number == 13:
        yield "case 1", lambda: m.repeated("go go now")=="go"
        yield "case 2", lambda: m.repeated("a ab") is None
    if number == 14:
        yield "case 1", lambda: m.parse("WARN alpha")==("WARN","alpha")
        yield "case 2", lambda: m.parse("INFO  a") is None
    if number == 15:
        yield "case 1", lambda: m.summary(["INFO a","WARN b","INFO b","WARN  a"])=={"INFO":2,"WARN":1}
        yield "case 2", lambda: m.summary(["bad"])=={}
