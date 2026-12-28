"""Verify the foundation track without changing any learner's exercise file."""
import ast
import contextlib
import io
import json
from pathlib import Path
import re
import tempfile
import unittest
from unittest.mock import Mock, patch

import foundation
import grader


class FoundationTests(unittest.TestCase):
    def test_catalog(self):
        self.assertEqual([grader.level_id(p) for p in grader.FOUNDATIONS],
                         [f"F{i:02}" for i in range(1, 11)])
        self.assertEqual(sum(grader.FOUNDATION_SIZES), 180)
        for folder, size in zip(grader.FOUNDATIONS, grader.FOUNDATION_SIZES):
            code = grader.level_id(folder)
            guide = (folder / "README.md").read_text(encoding="utf8")
            specs = json.loads((foundation.DATA / f"{code}.json").read_text(encoding="utf8"))
            self.assertEqual(len(specs), size)
            self.assertEqual(len(list(folder.glob("exercise_*.py"))), size)
            for index in range(1, size+1):
                path = grader.exercise_path(folder, index)
                with self.subTest(path=path):
                    source = path.read_text(encoding="utf-8-sig")
                    self.assertIn(f"]({path.name})", guide)
                    self.assertIn("# Study: https://", source)
                    self.assertIn("# Grading:", source)
                    command = f"python grader.py {code} {index:02}"
                    self.assertIn(command, source)
                    self.assertIn(command, guide)
                    tasks = re.findall(r"^# TODO (\d) -", source, re.M)
                    self.assertIn(len(tasks), (1, 2, 3))
                    self.assertEqual(tasks, ["1", "2", "3"][:len(tasks)])
                    self.assertNotRegex(source, r"(?m)^# TODO \d - (Run |Verify |Check the console)")
                    spec = foundation.specification(path)
                    self.assertTrue(spec["cases"])
                    if "fn" in spec:
                        self.assertIn(spec["fn"] + "(", source)
                    if spec.get("skill") not in (None, "Print", "Input", "Comment",
                                               "Sep", "End", "Nested", "SetValue", "TupleValue"):
                        self.assertTrue(issubclass(getattr(ast, spec["skill"]), ast.AST))
                    for case in spec["cases"]:
                        self.assertIsInstance(case["args"], list)
                        self.assertEqual(len(set(case) & {"output","expected","error","after","report"}), 1)

    def test_guide_links(self):
        for page in (grader.ROOT / "foundations").rglob("README.md"):
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf8")):
                if "://" not in link:
                    self.assertTrue((page.parent / link.split("#")[0]).exists(), (page, link))

    def test_only_current_exercise_prints(self):
        import os
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "F01_fixture"
            folder.mkdir()
            for i in range(1, 11):
                path = folder / f"exercise_{i:02}_fixture.py"
                path.write_text("pass" if i <= 2 else "# untouched", encoding="utf8")
                os.utime(path, (1000+i, 1000+i))

            def fake_grade(path, verbose):
                print("Your output:", path.name)
                return "passed" if path.read_text() == "pass" else "open"

            for focus, visible in [(None, 2), (1, 1), (2, 2)]:
                with patch.object(grader, "grade", fake_grade), \
                     contextlib.redirect_stdout(io.StringIO()) as output:
                    results = grader.grade_level(folder, focus)
                self.assertEqual(results.count("passed"), 2)
                self.assertEqual(output.getvalue().strip(),
                                 f"Your output: exercise_{visible:02}_fixture.py")

    def test_script_grader(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "F01_fixture"
            folder.mkdir()
            path = folder / "exercise_09_fixture.py"
            for source, state in [("# prompt", "open"), ("print('wrong')", "failed"),
                                  ("message = input()\nprint(message)", "passed"),
                                  ("print(input())\ninput()", "failed")]:
                path.write_text(source, encoding="utf8")
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    actual = grader.grade(path, True)
                self.assertEqual(actual, state, output.getvalue())
                if state == "passed":
                    self.assertIn("Your output: Two  words", output.getvalue())
                    self.assertIn("Score: 3/3", output.getvalue())

    def test_value_types(self):
        self.assertFalse(foundation.equal(True, 1))
        self.assertFalse(foundation.equal([1], [True]))
        self.assertTrue(foundation.equal(3.0, 3, numeric=True))
        self.assertFalse(foundation.equal(3.0, 3))
        self.assertTrue(foundation.equal({"a": [1]}, {"a": [1]}))

    def test_starter_comments_do_not_satisfy_the_comment_task(self):
        starter = grader.exercise_path(grader.FOUNDATIONS[0], 3)
        comments = "\n".join(line for line in starter.read_text(encoding="utf8").splitlines()
                             if line.startswith("# TODO"))
        self.assertFalse(foundation.skill_present(ast.parse(comments), comments, "Comment"))

    def test_function_checker_rejects_missing_input_and_wrong_result(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "F08_fixture"
            folder.mkdir()
            path = folder / "exercise_02_probe.py"
            for source, state in [("pass", "failed"), ("echo = str", "failed"),
                                  ("from copy import copy as echo", "passed")]:
                path.write_text(source, encoding="utf8")
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    result = grader.grade(path, True)
                self.assertEqual(result, state, output.getvalue())

    def test_temporary_files_and_exceptions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            case = {"file": "abc", "args": [], "expected": "abc"}
            foundation.check_call(Path.read_text, case, root / "read")
            with self.assertRaises(AssertionError):
                foundation.check_call(Path.read_text, dict(case, expected="abc!"), root / "bad")
            foundation.check_call(int, {"args":["bad"], "error":"ValueError"}, root)
            report = {"file":"unchanged", "args":[], "report":{"example":1}}
            writer = Mock(side_effect=lambda _, path: path.write_text('{"example":1}', encoding="utf8"))
            foundation.check_call(writer, report, root / "write")
            with self.assertRaises(AssertionError):
                foundation.check_call(Mock(), report, root / "stale")

    def test_default_follows_work_across_tracks(self):
        import os
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            intro = root / "F01_intro"
            core = root / "01_beginners"
            intro.mkdir()
            core.mkdir()
            first = intro / "exercise_01_first.py"
            other = core / "exercise_01_variables.py"
            first.write_text("# untouched", encoding="utf8")
            with patch.object(grader, "INTERMEDIATE", []), patch.object(grader, "FOUNDATIONS", [intro]), patch.object(
                grader, "COURSES", [core]
            ):
                self.assertEqual(grader.resume_levels(), [intro])
                other.write_text("age = 21", encoding="utf8")
                os.utime(other, (1000, 1000))
                self.assertEqual(grader.resume_levels(), [core])
                first.write_text("print(", encoding="utf8")
                self.assertEqual(grader.resume_levels(), [intro])

    def test_default_advances_and_preserves_numeric_progress(self):
        with tempfile.TemporaryDirectory() as tmp:
            history = Path(tmp) / "progress.json"
            grader.mastery.save_scores(history.with_name("mastery.json"), {"F01": [80]})
            history.write_text('{"sequence":2,"01":[1]}', encoding="utf8")
            with patch.object(grader, "HISTORY", history), patch("sys.argv", ["grader.py"]), \
                 patch.object(grader, "resume_levels", return_value=grader.FOUNDATIONS), \
                 patch.object(grader, "grade_level", side_effect=[["passed"]*10, ["open"]*15]), \
                 contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(grader.main(), 0)
            self.assertIn("Level F01", output.getvalue())
            self.assertIn("Next: python grader.py F02 01", output.getvalue())
            self.assertEqual(json.loads(history.read_text(encoding="utf8"))["01"], [1])

