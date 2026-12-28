"""Run one trusted local assessment submission in a fresh process."""
from collections.abc import Iterable, Iterator
from contextlib import redirect_stdout, redirect_stderr
from copy import deepcopy
import dataclasses
import inspect
import io
import json
from pathlib import Path
import runpy
import sys
import typing
from typing import get_type_hints

TYPES = {
    "I03": [
        (int, bool), (list[int], int), (list[str], str | None),
        (str | int, int), (dict[str, list[int]], int), (tuple[int, int], bool),
        (Iterable[int], list[int]), (list[dict[str, str]], dict[str, int]),
    ],
    "07": [
        (str, bool), (list[int], list[int]), (list[int], int | None),
        (str | int, str), (tuple[int, int], int), (dict[str, list[int]], str, list[int]),
        (list[dict[str, str]], int), (dict[str, list[int]], dict[str, int]),
    ],
}


def same(actual, expected):
    if type(actual) is not type(expected) or actual != expected:
        return False
    if isinstance(expected, list):
        return all(same(x, y) for x, y in zip(actual, expected))
    if isinstance(expected, dict):
        return all(same(actual[k], v) for k, v in expected.items())
    return True


def script(path, args, expected):
    output = io.StringIO()
    original = sys.stdin
    try:
        sys.stdin = io.StringIO("".join(line + "\n" for line in args))
        with redirect_stdout(output):
            runpy.run_path(str(path), run_name="__main__")
    finally:
        sys.stdin = original
    return output.getvalue().removesuffix("\n") == expected


def check_assertions(check, cases):
    for fault in range(-1, len(cases)):
        observed = set()

        def target(*args):
            for i, (inputs, result) in enumerate(cases):
                if same(list(args), inputs):
                    observed.add(i)
                    if result == {"raises": "ValueError"}:
                        if i != fault:
                            raise ValueError("invalid input")
                        return 0
                    if i == fault:
                        return not result if isinstance(result, bool) else None
                    return deepcopy(result)
            raise TypeError("Unexpected test input")

        try:
            check(target)
        except AssertionError:
            if fault < 0 or fault not in observed:
                return False
        else:
            if fault >= 0 or len(observed) != len(cases):
                return False
    return True


def box_case(cls, mode, args):
    if mode == "factory":
        assert isinstance(inspect.getattr_static(cls, "from_text"), classmethod)
        box = cls.from_text(*args)
        assert isinstance(box, cls)
    elif mode == "reader":
        box = cls(lambda: args[0])
    else:
        box = cls(args[0])
    if mode == "property":
        assert isinstance(cls.value, property) and cls.value.fset is None
    if mode == "copy":
        assert box.value is not args[0]
    if mode in ("dataclass", "frozen"):
        assert dataclasses.is_dataclass(cls) and box == cls(args[0])
    if mode == "frozen":
        assert cls.__dataclass_params__.frozen
        shifted = box.shifted(args[1])
        assert shifted is not box and isinstance(shifted, cls) and box.value == args[0]
        return shifted.value
    return box.value


def invoke(namespace, mode, args):
    if mode in {"box", "property", "dataclass", "factory", "copy", "frozen", "reader"}:
        return box_case(namespace["Box"], mode, args)
    solve = namespace["solve"]
    if mode == "closure":
        return solve(args[0])(args[1])
    if mode == "notify":
        calls = []
        solve(*args, calls.append)
        return calls
    if mode in ("iter", "once") and isinstance(args[0], list):
        args = [iter(args[0])]
    result = solve(*args)
    if mode == "iter":
        assert isinstance(result, Iterator)
        return list(result)
    return result


def check_function(path, row, index):
    namespace = runpy.run_path(str(path))
    mode = row["mode"]
    if mode == "checks":
        return check_assertions(namespace["check"], row["cases"])
    if mode == "typed":
        fn = namespace["solve"]
        hints = get_type_hints(fn)
        types = tuple(hints[key] for key in inspect.signature(fn).parameters) + (hints["return"],)
        expected = TYPES[path.parent.name][index - 2]
        if types != expected and not (
            expected[0] == Iterable[int] and types == (typing.Iterable[int], list[int])
        ):
            return False
    for inputs, expected in row["cases"]:
        original = deepcopy(inputs)
        args = inputs.copy()
        file = None
        if inputs and isinstance(inputs[0], dict) and "file" in inputs[0]:
            file = Path.cwd() / "input.txt"
            file.write_bytes(inputs[0]["file"].encode())
            args[0] = file
        if inputs and isinstance(inputs[-1], dict) and "callback" in inputs[-1]:
            args[-1] = {"wrap": lambda s: f"[{s}]", "double": lambda s: s*2}[inputs[-1]["callback"]]
        if mode == "typed" and path.parent.name == "I03" and index == 8:
            args[0] = iter(args[0])
        try:
            actual = invoke(namespace, mode, args)
        except ValueError:
            if expected != {"raises": "ValueError"}:
                return False
        else:
            if mode == "float":
                expected = float(expected)
            if expected == {"raises": "ValueError"} or not same(actual, expected):
                return False
        if not same(inputs, original) or file and file.read_bytes() != original[0]["file"].encode():
            return False
    return True


def main(path, index):
    bank = Path(__file__).parent / "assessment_cases" / f"{path.parent.name}.json"
    row = json.loads(bank.read_text(encoding="utf-8"))[index]
    if row["name"] != path.stem:
        return False
    if row["mode"] in ("script", "predict"):
        return all(script(path, args, expected) for args, expected in row["cases"])
    output = io.StringIO()
    with redirect_stdout(output), redirect_stderr(output):
        passed = check_function(path, row, index)
    return passed and not output.getvalue()


if __name__ == "__main__":
    if main(Path(sys.argv[1]), int(sys.argv[2])):
        print("OK")
    else:
        sys.exit(1)
