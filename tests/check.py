"""Behavior checks for the course. Run via grader.py."""
import ast
import algorithms
import beginners
import capstone_checks
import capstone_expenses
import foundation
import interview
from collections import deque
from contextlib import redirect_stdout
import dataclasses
from decimal import Decimal
from enum import Enum
import importlib.util
import inspect
import io
import json
from pathlib import Path
import re
import sys
import tempfile
import traceback
import typing
import unittest

from challenges import challenges

FAIL = "FAILED PASSWORD for root"
OK = "Accepted password"
event = {"source": "A", "message": "hi"}
pairs = list(zip("abaaa", "1x234"))
timeline = [(0,"a",FAIL),(60,"a",FAIL.lower()),(61,"b",FAIL),(60,"b",OK)]
hints = typing.get_type_hints


def raises(error, func, *args):
    with unittest.TestCase().assertRaises(error):
        func(*args)
    return True


def calculator(func):
    return [func(3,op,2) for op in "+-*/"] == [5,1,6,1.5]


def malformed(m):
    with unittest.TestCase().assertRaises(m.MalformedLimit) as caught:
        m.parse_limit("")
    return (issubclass(m.MalformedLimit, ValueError)
            and isinstance(caught.exception.__cause__, ValueError))


def read(m, text, expected):
    path = base / "log.txt"
    path.write_text(text, encoding="utf8")
    return m.read_log(path) == expected


def saved(m, counts):
    path = base / "report.json"
    m.save(path, counts.copy())
    return json.loads(path.read_text(encoding="utf8")) == counts


def books(m):
    a, b = m.Book("A","Jo"), m.Book("B","Lee")
    return a.author == "Jo" and b.author == "Lee" and a.title == "A"


def move(m):
    p = m.Point(1,2)
    q = p.move(3,-1)
    return (p.x,p.y,q.x,q.y) == (1,2,4,1) and isinstance(q,m.Point)


def baskets(m):
    a, b = m.Basket(), m.Basket()
    a.add("x")
    return a.items == ["x"] and b.items == []


def missing():
    raise FileNotFoundError


def consume(fn, items, first, second, rest):
    return fn(items) == first and fn(items) == second and items == rest


def ranking(m):
    data = {"b":2,"a":2,"c":4}
    before = list(data.items())
    return m.rank(data) == ["c","a","b"] and list(data.items()) == before


def typed(fn, *types):
    annotations = hints(fn)
    keys = [*inspect.signature(fn).parameters, "return"]
    return tuple(annotations.get(k) for k in keys) == types


def alias(t):
    return getattr(t,"__value__",t)


def generic(fn):
    t = hints(fn)["return"]
    return isinstance(t,typing.TypeVar) and typed(fn,list[t],t)


def box(cls):
    params = cls.__parameters__
    return len(params) == 1 and hints(cls)["value"] is params[0]


class Stub:
    def read(self):
        return [FAIL,OK,FAIL.lower()]


def reports(fn, items, expected, *args):
    seen = []
    fn(items,*args,seen.append)
    return seen == expected


def closures(m):
    a,b = m.minimum(3),m.minimum(5)
    return a("abcd") is True and b("abcd") is False


def iterator(m):
    it = m.iterate([1,2])
    return iter(it) is it and next(it)==1 and list(it)==[2] and list(it)==[]


def lazy(m):
    it = m.numbers(1_000_000)
    return inspect.isgenerator(it) and (next(it),next(it)) == (1,2)


def guarded(prefix=""):
    yield prefix + FAIL
    raise AssertionError("Read past the first match")


def summary_file(m, text, total, failed):
    path = base / "messages.txt"
    path.write_text(text, encoding="utf8")
    return m.summarize(path) == {"total": total, "failed": failed}


def monitor(m, limit):
    obj = m.Monitor(limit)
    obj.add("a", OK)
    if obj.flagged("a") is not False:
        return False
    obj.add("a", FAIL.lower())
    if obj.flagged("a") is not (limit == 1):
        return False
    obj.add("a", FAIL)
    return obj.flagged("a") is True and obj.flagged("b") is False


def totals_check(m):
    data = {"A":[1,3], "B":[]}
    return m.totals(data) == {"A":4,"B":0} and data == {"A":[1,3],"B":[]}


def delivery(m, messages, expected):
    seen = []
    count = m.deliver(messages, bool, str.upper, seen.append)
    return seen == expected and count == len(expected)


def batch_check(m):
    items = iter([1,2,3,4])
    batches = m.batches(items, 2)
    return inspect.isgenerator(batches) and next(batches) == [1,2] and next(items) == 3


def checks(m, key):
    if key == "0201":
        yield "uppercase", lambda: m.is_failed_login(FAIL) is True
        yield "success", lambda: m.is_failed_login(OK) is False
        yield "empty", lambda: m.is_failed_login("") is False
        yield "embedded mixed case", lambda: m.is_failed_login("log: Failed Password for Jo") is True
        yield "partial", lambda: m.is_failed_login("failed") is False
    if key == "0202":
        yield "both keys", lambda: m.record("A","ok") == {"source":"A","message":"ok"}
        yield "empty message", lambda: m.record("B","") == {"source":"B","message":""}
    if key == "0203":
        yield "endpoints", lambda: [m.validate(i) for i in (0,100)] == [0,100]
        yield "outside range", lambda: all(raises(ValueError,m.validate,i) for i in (-1,101))
    if key == "0214":
        yield "mixed lines", lambda: summary_file(m, FAIL+"\nok\nfailed password", 3, 2)
        yield "empty log", lambda: summary_file(m, "", 0, 0)
    if key == "0311":
        yield "threshold", lambda: monitor(m, 2)
        yield "separate sources", lambda: monitor(m, 1)
    if key == "0411":
        yield "rank and ties", lambda: m.activity_report([("B","z"),("A","x"),("B","z"),("C","y")]) == [("B",2),("A",1),("C",1)]
        yield "empty", lambda: m.activity_report([]) == []
    if key == "0711":
        yield "annotations", lambda: typed(m.totals,dict[str,list[int]],dict[str,int])
        yield "preserve input", lambda: totals_check(m)
    if key == "0811":
        yield "transform matches", lambda: delivery(m, ["a","","b"], ["A","B"])
        yield "no matches", lambda: delivery(m, [""], [])
    if key == "0911":
        yield "lazy batches", lambda: batch_check(m)
        yield "empty", lambda: list(m.batches(iter([]), 3)) == []
        yield "last batch", lambda: list(m.batches(iter([1,2,3]), 2)) == [[1,2],[3]]
    if key == "0204":
        yield "three", lambda: m.triangle(3)==["*","**","***"]
        yield "one", lambda: m.triangle(1)==["*"]
        yield "zero", lambda: m.triangle(0)==[]
    if key == "0205":
        yield "arithmetic", lambda: calculator(m.calculate)
        yield "separate module", lambda: m.calculate.__module__!=m.__name__
    if key == "0206":
        yield "default", lambda: m.greet("Ada")=="Hello, Ada!"
        yield "named", lambda: m.greet("Bo",title="Mr",punctuation=".")=="Hello, Mr Bo."
    if key == "0207":
        yield "internal spaces", lambda: m.parse("12:00 Jo hi  there")==("12:00","Jo","hi  there")
        yield "missing", lambda: raises(ValueError,m.parse,"12:00 Jo")
    if key == "0208":
        yield "midnight", lambda: m.elapsed("2025-01-01T23:59:58","2025-01-02T00:00:02")==4
        yield "day", lambda: m.elapsed("2025-01-01","2025-01-02")==86400
    if key == "0209":
        yield "cents", lambda: isinstance(m.cost("0.10",3),Decimal) and str(m.cost("0.10",3))=="0.30"
        yield "quantity", lambda: m.cost("1.25",4)==5
    if key == "0210":
        yield "valid", lambda: [m.parse_limit(x) for x in ("1","5")]==[1,5]
        yield "range", lambda: all(raises(m.OutOfRange,m.parse_limit,x) for x in ("0","6")) and issubclass(m.OutOfRange,ValueError)
        yield "cause", lambda: malformed(m)
    if key == "0211":
        yield "unicode", lambda: read(m,"Zoë\nB\n",["Zoë","B"])
        yield "empty", lambda: read(m,"",[])
        yield "missing", lambda: raises(FileNotFoundError,m.read_log,base/"missing")
    if key == "0212":
        yield "counts", lambda: saved(m,{"A":2})
        yield "replace", lambda: saved(m,{"B":3}) and saved(m,{})
    if key == "0213":
        yield "mixed", lambda: m.count_failures([FAIL,OK,FAIL.lower()])==2
        yield "empty", lambda: m.count_failures([])==0
    if key == "0301":
        yield "fields", lambda: m.Book("X","A").title=="X"
        yield "independent", lambda: books(m)
    if key == "0302":
        yield "equal", lambda: dataclasses.is_dataclass(m.Event) and m.Event(1,"a","x")==m.Event(1,"a","x")
        yield "source", lambda: m.Event(1,"a","x")!=m.Event(1,"b","x")
    if key == "0303":
        yield "move", lambda: move(m)
        yield "immutable", lambda: raises(AttributeError,setattr,m.Point(1,2),"x",9)
    if key == "0304":
        yield "valid", lambda: m.RetryPolicy(1).limit==1
        yield "invalid", lambda: issubclass(m.InvalidLimit,ValueError) and all(raises(m.InvalidLimit,m.RetryPolicy,x) for x in (0,-1))
    if key == "0305":
        yield "labels", lambda: issubclass(m.Level,Enum) and {x.name:x.value for x in m.Level}=={"LOW":"Low","MEDIUM":"Medium","HIGH":"High"}
        yield "unknown", lambda: raises(ValueError,m.Level,"Other")
    if key == "0306":
        yield "empty", lambda: m.Basket().items==[]
        yield "independent", lambda: baskets(m)
    if key == "0307":
        yield "subtotal", lambda: m.Item(4,2).subtotal()==8
        yield "total", lambda: m.Order([m.Item(4,2),m.Item(3,1)]).total()==11
        yield "empty", lambda: m.Order([]).total()==0
    if key == "0308":
        yield "plain", lambda: m.Plain().format(event)=="A: hi"
        yield "json", lambda: json.loads(m.Json().format(event))==event
    if key == "0309":
        yield "reader", lambda: m.Service(lambda:[FAIL,OK]).count()==1
        yield "file error", lambda: raises(FileNotFoundError,lambda:m.Service(missing).count())
    if key == "0310":
        yield "threshold", lambda: [m.Rule(3).flags(i) for i in (2,3,4)]==[False,True,True]
        yield "custom", lambda: m.Rule(5).flags(4) is False
    if key == "0401":
        yield "duplicates", lambda: m.rotate(["a","a","b"])==["b","a","a"]
        yield "empty", lambda: m.rotate([])==[]
    if key == "0402":
        yield "pair", lambda: m.point(2,3)==(2,3)
        yield "order", lambda: m.point(3,2)==(3,2)
    if key == "0403":
        yield "twice", lambda: consume(m.undo,["a","b","c"],"c","b",["a"])
        yield "empty", lambda: raises(IndexError,m.undo,[])
    if key == "0404":
        yield "order", lambda: consume(m.serve,deque("abc"),"a","b",deque("c"))
        yield "empty", lambda: raises(IndexError,m.serve,deque())
    if key == "0405":
        yield "repeats", lambda: m.users(["a","a","b"],["b","c"])==({"a","b","c"},{"b"})
        yield "empty", lambda: m.users([],[])==(set(),set())
    if key == "0406":
        yield "guest", lambda: m.role({"a":"guest"},"a")=="guest"
        yield "unknown", lambda: m.role({},"a") is None
        yield "updated", lambda: m.role({"a":"admin"},"a")=="admin"
    if key == "0407":
        yield "punctuation", lambda: m.counts("Red, red blue.")=={"red":2,"blue":1}
        yield "empty", lambda: m.counts("")=={}
    if key == "0408":
        yield "order", lambda: m.group(pairs)=={"a":["1","2","3","4"],"b":["x"]}
        yield "empty", lambda: m.group([])=={}
    if key == "0409":
        yield "ties", lambda: ranking(m)
        yield "empty", lambda: m.rank({})==[]
    if key == "0410":
        yield "limit", lambda: m.recent(pairs)=={"a":["2","3","4"],"b":["x"]}
        yield "short", lambda: m.recent(pairs[:1])=={"a":["1"]}
    if key == "0701":
        yield "annotations", lambda: typed(m.is_failed_login,str,bool)
        yield "behavior", lambda: m.is_failed_login(FAIL) is True and m.is_failed_login(OK) is False
    if key == "0702":
        yield "annotations", lambda: typed(m.scores,dict[str,list[int]],str,list[int] | None)
        yield "missing", lambda: m.scores({},"a") is None
        yield "empty", lambda: m.scores({"a":[]},"a")==[]
    if key == "0703":
        yield "annotations", lambda: typed(m.find,list[str],str,int | None)
        yield "first", lambda: m.find(["x"],"x")==0
        yield "absent", lambda: m.find([],"a") is None
    if key == "0704":
        yield "annotations", lambda: typed(m.identifier,str | int,str)
        yield "zeros", lambda: m.identifier("007")=="007" and m.identifier(7)=="7"
    if key == "0705":
        yield "point", lambda: alias(m.Point)==tuple[int,int]
        yield "route", lambda: alias(m.Route)==list[m.Point]
    if key == "0706":
        yield "required", lambda: typing.is_typeddict(m.Alert) and m.Alert.__required_keys__=={"source","count"}
        yield "optional", lambda: m.Alert.__optional_keys__=={"notes"} and hints(m.Alert)=={"source":str,"count":int,"notes":str}
    if key == "0707":
        yield "generic", lambda: generic(m.first)
        yield "values", lambda: m.first([3,4])==3 and m.first(["a"])=="a"
        yield "empty", lambda: raises(IndexError,m.first,[])
    if key == "0708":
        yield "generic", lambda: box(m.Box)
        yield "values", lambda: m.Box[int](2).value==2 and m.Box[dict](event).value==event
    if key == "0709":
        yield "protocol", lambda: getattr(m.Reader,"_is_protocol",False) and hints(m.Reader.read)["return"]==list[str] and typed(m.count,m.Reader,int)
        yield "reader", lambda: m.count(Stub())==2
    if key == "0710":
        yield "annotations", lambda: typed(m.summary,list[dict[str,str]],dict[str,int])
        yield "counts", lambda: m.summary([event,{"source":"B","message":FAIL}])=={"B":1}
        yield "invalid", lambda: raises(ValueError,m.summary,[{}])
    if key == "0801":
        yield "upper", lambda: m.select("upper")("Hi")=="HI"
        yield "lower", lambda: m.select("lower")("Hi")=="hi"
    if key == "0802":
        yield "spaces", lambda: m.blank("  ") is True and m.blank(" x ") is False
        yield "login", lambda: m.is_failed_login(FAIL) is True and m.is_failed_login(OK) is False
    if key == "0803":
        yield "mixed", lambda: m.normalize("Alice")=="alice"
        yield "uppercase", lambda: m.normalize("ALICE")=="alice"
    if key == "0804":
        yield "ties", lambda: m.by_length(["ab","zz","x"])==["x","ab","zz"]
        yield "empty", lambda: m.by_length([])==[]
    if key == "0805":
        yield "updates", lambda: reports(m.process,["a","b","c"],[1,2,3])
        yield "empty", lambda: reports(m.process,[],[])
    if key == "0806":
        yield "independent", lambda: closures(m)
        yield "boundary", lambda: m.minimum(3)("abc") is True
    if key == "0807":
        yield "spaces", lambda: m.clean("  ABC ")=="abc"
        yield "repeat", lambda: m.clean(m.clean(" Hi "))=="hi"
    if key == "0808":
        yield "known", lambda: m.matches("a",FAIL,{"a"}) is True and m.matches("a",OK,{"a"}) is False
        yield "unknown", lambda: all(m.matches("b",x,{"a"}) is False for x in (FAIL,OK))
    if key == "0809":
        yield "operations", lambda: m.dispatch("add",2,4)==6 and m.dispatch("subtract",2,4)==-2
        yield "unknown", lambda: raises(ValueError,m.dispatch,"?",2,3)
    if key == "0810":
        yield "matches", lambda: reports(m.process,["x","","a"],["x","a"],bool)
        yield "swap rule", lambda: reports(m.process,["X","y"],["X"],str.isupper)
    if key == "0901":
        yield "five", lambda: m.squares(5)==[1,4,9,16,25]
        yield "zero", lambda: m.squares(0)==[]
    if key == "0902":
        yield "spaces", lambda: m.nonblank([" a "," ","","b"])==[" a ","b"]
        yield "empty", lambda: m.nonblank([])==[]
    if key == "0903":
        yield "duplicates", lambda: m.names([{"username":"Jo"},{},{"username":"JO"}])==["jo","jo"]
        yield "empty", lambda: m.names([])==[]
    if key == "0904":
        yield "empty day", lambda: m.flatten([["a"],[],["b","c"]])==["a","b","c"]
        yield "empty", lambda: m.flatten([])==[]
    if key == "0905":
        yield "exhaustion", lambda: iterator(m)
        yield "empty", lambda: list(m.iterate([]))==[]
    if key == "0906":
        yield "lazy", lambda: lazy(m)
        yield "range", lambda: list(m.numbers(3))==[1,2,3] and list(m.numbers(0))==[]
    if key == "0907":
        yield "early", lambda: m.first_failure(guarded())==FAIL
        yield "missing", lambda: m.first_failure(iter([OK])) is None
    if key == "0908":
        yield "summary", lambda: m.stats([1,2,6])==(1,6,3)
        yield "fraction", lambda: m.stats([1,2])==(1,2,1.5)
        yield "empty", lambda: raises(ValueError,m.stats,[])
    if key == "0909":
        yield "cutoff", lambda: m.window(timeline,60)=={"a":2}
        yield "advance", lambda: m.window(timeline,61)=={"a":1,"b":1}
    if key == "0910":
        yield "lazy", lambda: next(m.sources(guarded("A ")))=="A"
        yield "order", lambda: list(m.sources(iter(["A "+OK,"B "+FAIL,"B "+FAIL.lower()])))==["B","B"]


class LearnerOutput(io.StringIO):
    """Capture a bounded preview, including prints before an exception."""

    def __init__(self, path):
        super().__init__()
        self.filename = str(path)
        self.labels = {}
        self.recheck = False
        self.todos = {}
        current = None
        for number, line in enumerate(path.read_text(encoding="utf-8-sig").splitlines(), 1):
            marker = re.match(r"\s*#\s*TODO\s+(\d+)\b", line)
            if marker:
                current = marker[1]
            self.todos[number] = current

    def write(self, text):
        start = self.tell()
        chunk = text[:8000-start]
        if chunk:
            frame = sys._getframe(1)
            while frame and frame.f_code.co_filename != self.filename:
                frame = frame.f_back
            todo = self.todos.get(frame.f_lineno) if frame else None
            self.labels[start] = todo
            for match in re.finditer("\n", chunk):
                self.labels[start + match.end()] = todo
            super().write(chunk)
        return len(text)

    def capture_lines(self, function, *args):
        self.recheck = True
        start = self.tell()
        function(*args)
        return self.getvalue()[start:].splitlines()

    def display(self, previous=None):
        text = self.getvalue()
        if self.recheck and previous is not None and text == previous.getvalue() and self.labels == previous.labels:
            return
        if text:
            offset = 0
            for line in text.removesuffix("\n").split("\n"):
                todo = self.labels.get(offset)
                print(f"Your TODO {todo} output:" if todo else "Your output:", line)
                offset += len(line) + 1
            if len(text) >= 8000:
                print("[Output limited to 8000 characters]")
            print()


def describe_error(path, error):
    frames = traceback.extract_tb(error.__traceback__)
    frame = next((f for f in reversed(frames) if Path(f.filename) == path), None)
    where = f"{path.name}, line {frame.lineno}: " if frame else ""
    message = str(error)
    if isinstance(error, AssertionError) and not message:
        message = "Check the expected result in this assertion."
    if isinstance(error, NameError) and error.name == "true":
        message += ". Boolean values in Python start with a capital letter."
    return f"{where}{type(error).__name__}: {message}"


def main(path):
    if path.parent.name.startswith("F"):
        return foundation.grade(path, base, lambda: LearnerOutput(path), describe_error)
    key = path.parent.name[:2] + path.stem.split("_", 2)[1]
    sys.path.insert(0, str(path.parent))
    spec = importlib.util.spec_from_file_location(path.stem,path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[path.stem] = module
    output = LearnerOutput(path)
    try:
        with redirect_stdout(output):
            spec.loader.exec_module(module)
    except Exception as error:
        output.display()
        print("[FAIL]", describe_error(path, error))
        return 1
    output.display()
    previous = output
    if path.parent.name.startswith("C01_"):
        tests = capstone_expenses.checks(module, int(key[2:]), base)
    elif path.parent.name.startswith("C"):
        tests = capstone_checks.checks(module, path, base)
    elif path.parent.name.startswith("I"):
        import phase_two
        module.__grader_import_output__ = output.getvalue()
        tests = phase_two.checks(module, int(path.parent.name[1:3]), int(key[2:]))
    elif key.startswith("01"):
        tests = beginners.checks(module, int(key[2:]), ast.parse(path.read_bytes()), output.getvalue())
    elif key.startswith("05"):
        tests = algorithms.checks(module, int(key[2:]))
    elif key.startswith("10"):
        tests = challenges(module, int(key[2:]), path)
    elif key.startswith("06"):
        tests = interview.checks(module, int(key[2:]))
    else:
        tests = checks(module, key)
    passed = total = 0
    lines = path.read_text(encoding="utf-8-sig").splitlines()
    contract = "Review the exercise prompt"
    for index, line in enumerate(lines):
        if line.startswith("# Grading:"):
            contract = line
            for continuation in lines[index+1:]:
                if not continuation.startswith("#   "):
                    break
                contract += " " + continuation[4:]
            break
    for name, test in tests:
        total += 1
        try:
            captured = LearnerOutput(path)
            try:
                with redirect_stdout(captured):
                    ok = test()
            finally:
                captured.display(previous)
                if captured.getvalue():
                    previous = captured
            if not ok:
                hint = {
                    "embedded mixed case": "Check for a match anywhere in the message.",
                    "uppercase": "Trace both strings before comparing case.",
                    "uneven": "How many tickets remain after assigning whole shares?",
                    "exact": "What should remain after an exact split?",
                    "boundaries": "Trace the first value belonging to each category.",
                    "independent": "Check which instance owns each value.",
                    "ties": "Trace the relative order of equal keys.",
                    "early": "When can you stop requesting another item?",
                    "cutoff": "Check both endpoints of the time interval.",
                    "expected behavior": "Run through each assertion with the specified result.",
                }.get(name, "Trace this case against the grading comment.")
                if name.startswith("detect incorrect"):
                    hint = "Would your assertion fail if this case returned the wrong result?"
                raise AssertionError(hint)
        except Exception as error:
            print(f"[FAIL] {name}: {describe_error(path, error)}")
        else:
            print(f"[PASS] {name}")
            passed += 1
    print(f"Score: {passed}/{total}")
    if passed != total or not total:
        print(contract)
        return 1
    print("Checks complete")
    return 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as directory:
        base = Path(directory)
        sys.exit(main(Path(sys.argv[1])))
