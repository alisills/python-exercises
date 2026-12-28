"""Validate the capstone catalog and exercise the shared contract runner."""
import contextlib
from dataclasses import make_dataclass
import hashlib
import io
import json
from pathlib import Path
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import Mock

import capstone_checks as runner
import grader


class ProjectContracts(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)

    def test_catalog_and_examples(self):
        codes = [f"C{i:02}" for i in range(1, 16)]
        self.assertEqual([grader.level_id(p) for p in grader.CAPSTONES], codes)
        index = (grader.ROOT / "capstones/README.md").read_text(encoding="utf-8")
        for folder in grader.CAPSTONES[1:]:
            code = grader.level_id(folder)
            self.assertIn(folder.name + "/README.md", index)
            spec = runner.contracts(code)
            samples = json.loads((folder / "sample.json").read_text(encoding="utf-8"))
            guide = (folder / "README.md").read_text(encoding="utf-8")
            self.assertEqual({item["name"] for item in spec.values()}, set(samples))
            self.assertEqual(set(spec), {p.stem for p in folder.glob("exercise_*.py")})
            for number in range(1, 6):
                path = grader.exercise_path(folder, number)
                with self.subTest(code=code, number=number):
                    self.assertIn(path.name, guide)
                    self.assertIn(f"python grader.py {code} {number:02}", guide)
                    contract = spec[path.stem]
                    cases = contract["cases"]
                    self.assertGreaterEqual(len(cases), 2)
                    sample = {key: val for key, val in cases[0].items()
                              if key not in {"stream", "once", "book", "typed"}}
                    self.assertEqual(sample, samples[contract["name"]])
                    self.assertEqual(len(list(runner.checks(None, path, self.root))), len(cases))

    def test_reject_incorrect_returns_for_every_milestone(self):
        for folder in grader.CAPSTONES[1:]:
            for path in folder.glob("exercise_*.py"):
                with self.subTest(path=path):
                    module = Mock()
                    base = self.root / path.parent.name / path.stem
                    base.mkdir(parents=True)
                    _, check = next(runner.checks(module, path, base))
                    with self.assertRaises((AssertionError, TypeError, FileNotFoundError)):
                        check()

    def test_laziness(self):
        self.assertEqual(runner.lazy_result(iter, [3, 4], 1), [3, 4])
        with self.assertRaises(AssertionError):
            runner.lazy_result(lambda items: iter(list(items)), [3, 4], 1)

    def test_mutation_and_error_cases(self):
        case = {"args": [[1, 2]], "result": 2}
        with self.assertRaises(AssertionError):
            runner.run_case(SimpleNamespace(take=lambda items: items.pop()), "take",
                            case, self.root / "changed")
        fn = Mock(side_effect=ValueError("rejected"))
        invalid = {"args": [], "error": True, "read": {"saved": 1}}
        self.assertTrue(runner.run_case(SimpleNamespace(check=fn), "check", invalid, self.root / "error"))

    def test_dataclass_fixture(self):
        module = SimpleNamespace(Book=make_dataclass("Book", [("copy_id", str), ("title", str)]))
        path = grader.exercise_path(grader.CAPSTONES[5], 1)
        for label, check in runner.checks(module, path, self.root):
            self.assertTrue(check(), label)

    def test_file_digest_fixtures(self):
        module = SimpleNamespace(digest=lambda p: hashlib.sha256(p.read_bytes()).hexdigest())
        path = grader.exercise_path(grader.CAPSTONES[12], 1)
        for label, check in runner.checks(module, path, self.root):
            self.assertTrue(check(), label)

    def test_two_digit_checker_dispatch(self):
        folder = self.root / "C15_mini_siem"
        folder.mkdir()
        path = folder / "exercise_01_normalize.py"
        path.write_text("def normalize(line): return None", encoding="utf-8")
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(grader.grade(path, True), "failed")
        self.assertIn("[FAIL] normalize case 1", output.getvalue())
        self.assertIn("[PASS] normalize case 2", output.getvalue())
