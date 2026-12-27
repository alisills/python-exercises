"""Grade Phase 1 scripts with independent inputs, and later functions with fixtures."""
import ast
import builtins
from copy import deepcopy
from contextlib import redirect_stdout
import io
import json
import math
from pathlib import Path
import sys
import tokenize
from types import ModuleType

DATA = Path(__file__).with_name("foundations")


def specification(path):
    level = path.parent.name.split("_")[0]
    number = path.stem.split("_")[1]
    return json.loads((DATA / f"{level}.json").read_text(encoding="utf8"))[number]


def skill_present(tree, source, skill):
    if not skill or skill in ("TupleValue", "SetValue"):
        return True
    nodes = list(ast.walk(tree))
    if skill == "Comment":
        comments = tokenize.generate_tokens(io.StringIO(source).readline)
        return any(t.type == tokenize.COMMENT
                   and t.string.lstrip("# ").startswith("print")
                   and "Draft" in t.string for t in comments)
    if skill in ("Print", "Input"):
        return any(isinstance(n, ast.Call) and getattr(n.func, "id", "") == skill.lower()
                   for n in nodes)
    if skill in ("Sep", "End"):
        return any(isinstance(n, ast.keyword) and n.arg == skill.lower() for n in nodes)
    if skill == "Nested":
        return any(isinstance(n, (ast.For, ast.While)) and any(
            child is not n and isinstance(child, (ast.For, ast.While)) for child in ast.walk(n))
            for n in nodes)
    if skill == "Add":
        return any(isinstance(n, ast.Add) for n in nodes) or any(
            isinstance(n, ast.Call) and getattr(n.func, "id", "") == "sum" for n in nodes)
    return any(isinstance(n, getattr(ast, skill)) for n in nodes)


def equal(value, expected, numeric=False):
    if numeric and type(value) in (float, int) and type(expected) in (float, int):
        return math.isclose(value, expected, rel_tol=1e-9, abs_tol=1e-9)
    if type(value) is not type(expected):
        return False
    if isinstance(expected, (list, tuple)):
        return len(value) == len(expected) and all(equal(v, e) for v, e in zip(value, expected))
    if isinstance(expected, dict):
        return value.keys() == expected.keys() and all(equal(value[k], v) for k, v in expected.items())
    return value == expected


def compare(label, value, expected, numeric=False):
    if not equal(value, expected, numeric):
        raise AssertionError(f"{label} expected {expected!r} ({type(expected).__name__}), "
                             f"got {value!r} ({type(value).__name__})")


def check_script(namespace, case, output, level, skill):
    if "output" in case:
        actual = output.removesuffix("\n")
        compare("Printed text", actual, case["output"])
        if not output:
            raise AssertionError("Print a line even when the line is empty.")
    if "expected" in case:
        if "result" not in namespace:
            raise AssertionError("Store the answer in result at the top level.")
        expected = case["expected"]
        if skill == "TupleValue":
            expected = tuple(expected)
        if skill == "SetValue":
            expected = set(expected)
        compare("result", namespace["result"], expected, level == "F03")
    for name, expected in case.get("values", {}).items():
        if name not in namespace:
            raise AssertionError(f"Create a variable named {name}.")
        if name in case.get("float", []):
            expected = float(expected)
        compare(name, namespace[name], expected)


def check_call(fn, case, directory):
    args = deepcopy(case["args"])
    if "file" in case:
        directory.mkdir()
        source = directory / case.get("filename", "sample.txt")
        if case["file"] is not None:
            source.write_text(case["file"], encoding="utf8")
        args.insert(0, source)
        if "report" in case:
            report = directory / "report.json"
            report.write_text('{"old":true}', encoding="utf8")
            args.append(report)
    if "kwargs" in case:
        kwargs = case["kwargs"]
    else:
        kwargs = {}
    if "error" in case:
        try:
            fn(*args, **kwargs)
        except getattr(builtins, case["error"]) as error:
            if "cause" in case and not isinstance(error.__cause__, getattr(builtins, case["cause"])):
                raise AssertionError("Preserve the original conversion error as the cause.")
            return
        raise AssertionError("Expected " + case["error"])
    value = fn(*args, **kwargs)
    name = getattr(fn, "__name__", "")
    if name in ("add_copy", "collect", "total_cost") and args != case["args"]:
        raise AssertionError("Keep the caller's list unchanged.")
    if name == "collect" and len(args) == 1:
        compare("Second call", fn("another"), ["another"])
    if "file" in case and "after" not in case:
        compare("Input file", source.read_text(encoding="utf8") if source.exists() else None, case["file"])
    if "expected" in case:
        compare("Return value", value, case["expected"], case.get("numeric", False))
    if "after" in case:
        compare("File contents", source.read_text(encoding="utf8"), case["after"])
    if "report" in case:
        compare("Report", json.loads(report.read_text(encoding="utf8")), case["report"])


def grade(path, directory, output_type, describe_error):
    spec = specification(path)
    level = path.parent.name.split("_")[0]
    source = path.read_text(encoding="utf-8-sig")
    tree = ast.parse(source, str(path))
    skill = spec.get("skill")
    script = compile(tree, str(path), "exec")
    passed = 0
    cases = spec["cases"]
    original_input = sys.stdin
    for index, case in enumerate(cases, 1):
        output = output_type()
        module = ModuleType(path.stem)
        module.__file__ = str(path)
        sys.modules[path.stem] = module
        fn = spec.get("fn")
        label = case.get("label") or repr(case["args"])
        if not fn and not case["args"]:
            label = "saved script"
        try:
            with redirect_stdout(output):
                sys.stdin = io.StringIO("".join(str(s) + "\n" for s in case["args"]) if not fn else "")
                exec(script, module.__dict__)
                if fn:
                    if not callable(getattr(module, fn, None)):
                        raise AssertionError(f"Define the function {fn} in this file.")
                    check_call(getattr(module, fn), case, directory / str(index))
                else:
                    if sys.stdin.read():
                        raise AssertionError("Read all supplied input lines.")
                    check_script(module.__dict__, case, output.getvalue(), level, skill)
        except Exception as error:
            output.display()
            print(f"[FAIL] {label}: {describe_error(path, error)}")
        else:
            output.display()
            print(f"[PASS] {label}")
            passed += 1
        finally:
            sys.stdin = original_input
    total = len(cases)
    if not skill_present(tree, source, skill):
        print(f"[FAIL] Practice the requested technique ({skill}).")
        total += 1
    print(f"Score: {passed}/{total}")
    if passed != total or not total:
        return 1
    print("Checks complete")
    return 0
