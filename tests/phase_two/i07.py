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
    if number == 16:
        yield "order and duplicates", lambda: m.extract_ips(
            "src 192.0.2.4\t198.51.100.7  192.0.2.4"
        ) == ["192.0.2.4", "198.51.100.7", "192.0.2.4"]
        yield "inclusive limits", lambda: m.extract_ips(
            "0.0.0.0 255.255.255.255 256.1.1.1 1.1.1.999"
        ) == ["0.0.0.0", "255.255.255.255"]
        yield "whole tokens and literal dots", lambda: m.extract_ips(
            "src=192.0.2.1 192.0.2.1, 1x2x3x4 1.2.3 1.2.3.4.5"
        ) == []
        yield "ASCII and leading zeros", lambda: m.extract_ips(
            "01.0.0.1 1.00.2.3 1.2.3.４ 1.0.2.3"
        ) == ["1.0.2.3"]
        yield "empty line", lambda: m.extract_ips("") == []
    if number == 17:
        yield "threshold and full counts", lambda: m.failed_logins(
            ["FAIL sam", "FAIL jo", "OK sam", "FAIL sam", "FAIL kim", "FAIL jo", "FAIL jo"], 2
        ) == {"sam": 2, "jo": 3}
        yield "exact record format", lambda: m.failed_logins(
            ["fail sam", "FAIL  sam", "FAIL sam ", "FAIL\tjo", "FAIL Jo", "FAIL a1",
             "FAIL é", "FAIL ", "XFAIL jo", "FAIL sam\n", "OK sam", "FAIL a"], 1
        ) == {"a": 1}
        yield "below threshold", lambda: m.failed_logins(["FAIL jo", "FAIL jo"], 3) == {}
        yield "empty batch", lambda: m.failed_logins([], 1) == {}
        yield "independent batches and unchanged input", lambda: independent_batches(m)


def independent_batches(module):
    lines = ["FAIL kim", "OK kim", "FAIL kim"]
    before = lines.copy()
    return (module.failed_logins(lines, 2) == {"kim": 2}
            and lines == before
            and module.failed_logins(["FAIL kim"], 2) == {})
