"""Behavior checks for C01. All ledger paths belong to the grading process."""
from copy import deepcopy
import csv
from functools import partial


HEADER = ["category", "description", "cents"]
BUS = {"category": "Travel", "description": "Bus", "cents": 275}
LUNCH = {"category": "Food", "description": 'Café, "lunch"', "cents": 825}
SMALL = {"category": "travel", "description": "  Ticket  ", "cents": 1}
PURCHASES = [BUS, LUNCH, BUS.copy(), SMALL]
REPORT = {"total_cents": 1376, "by_category": {"Travel": 550, "Food": 825, "travel": 1}}
EMPTY = {"total_cents": 0, "by_category": {}}
RECORDS = [
    [*HEADER],
    ["Travel", "Bus", "275"],
    ["Food", 'Café, "lunch"', "825"],
    ["Travel", "Bus", "275"],
    ["travel", "  Ticket  ", "1"],
]


def expect(actual, expected):
    if type(actual) is not type(expected) or actual != expected:
        raise AssertionError(f"Expected {expected!r}, received {actual!r}")
    if isinstance(expected, dict):
        for key, value in expected.items():
            expect(actual[key], value)
    elif isinstance(expected, list):
        for item, value in zip(actual, expected):
            expect(item, value)


def unchanged_call(function, original, *args):
    supplied = deepcopy(original)
    result = function(*args, supplied)
    expect(supplied, original)
    return result


def validate(module, row, expected):
    expect(unchanged_call(module.is_valid, row), expected)
    return True


def verify_csv(path, records):
    with path.open(encoding="utf-8", newline="") as stream:
        expect(list(csv.reader(stream)), records)


def save(module, path, rows, records, replace=False):
    if replace:
        path.write_text("old,data\n", encoding="utf-8")
    unchanged_call(module.save_expenses, rows, path)
    verify_csv(path, records)
    return True


def load(module, path, records, rows):
    with path.open("w", encoding="utf-8", newline="") as stream:
        csv.writer(stream).writerows(records)
    before = path.read_bytes()
    expect(module.load_expenses(path), rows)
    expect(path.read_bytes(), before)
    return True


def missing(module, path):
    try:
        module.load_expenses(path)
    except FileNotFoundError:
        return not path.exists()
    raise AssertionError("Expected FileNotFoundError for a missing ledger")


def summarize(module, rows, report):
    expect(unchanged_call(module.summarize, rows), report)
    return True


def integrate(module, path):
    for rows, records, report in (
        (PURCHASES, RECORDS, REPORT),
        ([BUS], RECORDS[:2], {"total_cents": 275, "by_category": {"Travel": 275}}),
        ([], RECORDS[:1], EMPTY),
    ):
        expect(unchanged_call(module.track, rows, path), report)
        verify_csv(path, records)
    return True


def reject(module, path, invalid, existing):
    old = b"category,description,cents\nFood,Tea,125\n"
    if existing:
        path.write_bytes(old)
    rows = [BUS, invalid]
    supplied = deepcopy(rows)
    try:
        module.track(path, supplied)
    except ValueError:
        expect(supplied, rows)
        expect(path.read_bytes() if path.exists() else None, old if existing else None)
        return True
    raise AssertionError("Expected ValueError for an invalid batch")


def checks(module, number, base):
    if number == 1:
        for name, row, valid in [
            ("ordinary expense", BUS, True),
            ("one cent and padded text", SMALL, True),
            ("missing fields", {}, False),
            ("missing description", {"category": "A", "cents": 5}, False),
            ("unexpected field", dict(BUS, extra=1), False),
            ("blank category", dict(BUS, category=" \t"), False),
            ("blank description", dict(BUS, description=""), False),
            ("numeric description", dict(BUS, description=7), False),
            ("missing category value", dict(BUS, category=None), False),
        ]:
            yield name, partial(validate, module, row, valid)
        for amount in (0, -1, True, 1.0, "50", None):
            yield f"reject cents {amount!r}", partial(validate, module, dict(BUS, cents=amount), False)
    elif number == 2:
        yield "create CSV with quoted fields", partial(save, module, base/"new.csv", PURCHASES, RECORDS)
        yield "replace with header only", partial(save, module, base/"old.csv", [], RECORDS[:1], True)
    elif number == 3:
        yield "ordered purchases and integer cents", partial(load, module, base/"full.csv", RECORDS, PURCHASES)
        yield "header only", partial(load, module, base/"empty.csv", RECORDS[:1], [])
        yield "missing file", partial(missing, module, base/"missing.csv")
    elif number == 4:
        yield "duplicates and case-sensitive categories", partial(summarize, module, PURCHASES, REPORT)
        yield "no purchases", partial(summarize, module, [], EMPTY)
    elif number == 5:
        yield "create, replace and clear", partial(integrate, module, base/"ledger.csv")
        yield "preserve prior ledger", partial(reject, module, base/"old.csv", dict(BUS, cents=0), True)
        yield "avoid creating invalid ledger", partial(reject, module, base/"new.csv", {}, False)
