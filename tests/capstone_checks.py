"""Run C02-C15 acceptance cases with isolated paths and fresh arguments."""
from copy import deepcopy
from dataclasses import asdict, is_dataclass
from functools import partial
import json
from pathlib import Path
from typing import get_type_hints

from capstone_expenses import expect


CASES = Path(__file__).parent / "capstone_cases"


def contracts(code):
    return json.loads((CASES / f"{code}.json").read_text(encoding="utf-8"))


def prepare(case, root):
    root.mkdir()
    if "folder" in case:
        for name, data in case["folder"].items():
            path = root / name
            path.parent.mkdir(exist_ok=True)
            path.write_bytes(data.encode("utf-8"))
        return root
    if "bytes" in case or "text" in case:
        path = root / "input.txt"
        path.write_bytes(case.get("bytes", case.get("text")).encode("utf-8"))
        return path
    if any(key in case for key in ("read", "missing", "write")):
        path = root / "records.json"
        if "read" in case:
            path.write_text(json.dumps(case["read"]), encoding="utf-8")
        return path
    return None


def contents(root):
    return {p.relative_to(root): p.read_bytes() for p in root.rglob("*") if p.is_file()}


def lazy_result(fn, items, first_limit):
    consumed = []

    def source():
        for item in items:
            consumed.append(item)
            yield item

    result = fn(source())
    if iter(result) is not result or consumed:
        raise AssertionError("Return an iterator without consuming input at call time.")
    sentinel = object()
    first = next(result, sentinel)
    if len(consumed) > first_limit:
        raise AssertionError("The first result read too far ahead.")
    return [] if first is sentinel else [first, *result]


def run_case(module, name, case, root):
    fn = getattr(module, name)
    data = deepcopy(case["args"])
    args = data.copy()
    path = prepare(case, root)
    original = contents(root)
    if "once" in case:
        index = case["once"]
        args[index] = iter(args[index])
    if path is not None:
        args.insert(0, path)
    if case.get("typed"):
        expect(get_type_hints(fn), {"tasks": list[dict], "return": list[str]})
    if case.get("error"):
        try:
            fn(*args)
        except ValueError:
            pass
        else:
            raise AssertionError("Expected ValueError for invalid input.")
    else:
        actual = lazy_result(fn, data[0], case["stream"]) if "stream" in case else fn(*args)
        if case.get("book"):
            if not is_dataclass(fn) or not isinstance(actual, fn) or actual != fn(*args):
                raise AssertionError("Book must be a dataclass with value equality.")
            expect(get_type_hints(fn), {"copy_id": str, "title": str})
            actual = asdict(actual)
        if "result" in case:
            expect(actual, case["result"])
    expect(data, case["args"])
    if "write" in case:
        expect(json.loads(path.read_text(encoding="utf-8")), case["write"])
    else:
        expect(contents(root), original)
    return True


def checks(module, path, base):
    contract = contracts(path.parent.name[:3])[path.stem]
    for i, case in enumerate(contract["cases"], 1):
        label = f"{contract['name']} case {i}"
        if case["args"]:
            label += f" {case['args']!r}"
        yield label, partial(run_case, module, contract["name"], case, base / str(i))
