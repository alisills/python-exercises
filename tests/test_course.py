"""Repository checks that also run on untouched starters."""
import ast
import contextlib
import io
from pathlib import Path
import re
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import check
import grader


class CourseTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        history = patch.object(grader, "HISTORY", Path(directory.name) / "history.json")
        history.start()
        self.addCleanup(history.stop)
        # These tests exercise the original dashboard after mastery is earned.
        grader.mastery.save_scores(
            grader.HISTORY.with_name("mastery.json"),
            {grader.level_id(folder): [80] for folder in grader.COURSES},
        )

    def test_completion_before_automatic_level_change(self):
        first = ["open"] * 20
        def run_dashboard():
            with patch("sys.argv", ["grader.py", "--core"]), patch.object(
                grader, "grade_level", side_effect=[first, ["open"] * 14]
            ), contextlib.redirect_stdout(io.StringIO()) as output:
                grader.main()
            return output.getvalue()

        first[0] = "failed"
        self.assertNotIn("complete!", run_dashboard())
        first[0] = "passed"
        message = run_dashboard()
        self.assertIn("Exercise 01 complete!", message)
        self.assertIn("Congratulations! Exercise 01 complete!", message)
        self.assertNotIn("You completed Level", message)
        self.assertNotIn("complete!", run_dashboard())
        first[:19] = ["passed"] * 19
        run_dashboard()
        first[-1] = "passed"
        message = run_dashboard()
        self.assertIn("Exercise 20 complete!", message)
        self.assertIn("Congratulations! You completed Level 01 - Beginners", message)
        self.assertIn("02_developers", message)
        self.assertNotIn("Congratulations", run_dashboard())

    def test_each_exercise_has_instructions_and_checks(self):
        self.assertEqual([p.name[:2] for p in grader.COURSES],
                         [f"{i:02}" for i in range(1, 11)])
        for folder in grader.COURSES:
            course = folder.name[:2]
            guide = (folder / "README.md").read_text(encoding="utf-8")
            size = grader.LEVEL_SIZES[int(course)-1]
            self.assertEqual(len(list(folder.glob("exercise_*.py"))), size)
            for number in range(1, size + 1):
                with self.subTest(course=course, exercise=number):
                    path = grader.exercise_path(folder, number)
                    self.assertIn("# Grading:", path.read_text(encoding="utf-8-sig"))
                    self.assertIn(f"]({path.name})", guide)
                    self.assertIn(f"python grader.py {course} {number:02}", guide)
                    if course == "01":
                        cases = check.beginners.checks(None, number, ast.parse(""), "")
                    elif course == "05":
                        cases = check.algorithms.checks(None, number)
                    elif course == "10":
                        cases = check.challenges(None, number, path)
                    elif course == "06":
                        cases = check.interview.checks(None, number)
                        starter = path.read_text(encoding="utf8")
                        self.assertIn("# Study: https://", starter)
                        self.assertIn("# https://leetcode.com/problems/", starter)
                        self.assertIn(check.interview.cases_for(number)[0] + "(", starter)
                    else:
                        cases = check.checks(None, f"{course}{number:02}")
                    self.assertGreaterEqual(len(list(cases)), 2)

    def test_prep_recommendation_after_pass(self):
        states = ["passed"] + ["open"] * 23
        with patch("sys.argv", ["grader.py", "06", "01"]), patch.object(
            grader, "grade_level", return_value=states
        ), contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(grader.main(), 0)
        self.assertIn("Try next on LeetCode: Contains Duplicate", output.getvalue())
        self.assertIn("06_leetcode_prep", output.getvalue())
        self.assertNotIn("01_beginners", output.getvalue())

    def test_prep_checker_rejects_mutated_input(self):
        def mutate(values):
            values.clear()
            return []
        from types import SimpleNamespace
        with self.assertRaisesRegex(AssertionError, "unchanged"):
            check.interview.verify(SimpleNamespace(probe=mutate), "probe", ([1],), [], 1)

    def test_prep_node_inputs(self):
        chain = check.interview.chain(["a", "b"])
        self.assertEqual(chain.next.val, "b")
        self.assertIsNone(chain.next.next)
        tree = check.interview.tree((3, None, (7, None, None)))
        self.assertIsNone(tree.left)
        self.assertEqual(tree.right.val, 7)

    def test_prep_study_path(self):
        guide = (grader.PREP / "README.md").read_text(encoding="utf8")
        algorithms = grader.PREP.parent / "05_algorithms"
        lessons = (algorithms / "README.md").read_text(encoding="utf8")
        links = set()
        for number in range(1, 25):
            with self.subTest(number=number):
                text = grader.exercise_path(grader.PREP, number).read_text(encoding="utf8")
                review = re.search(r"^# Review: (.+)$", text, re.M).group(1)
                path = (grader.PREP / review).resolve()
                self.assertEqual(path.parent, algorithms)
                self.assertTrue(path.is_file())
                self.assertIn(review, guide)
                self.assertIn(f"#prep-{number:02}", lessons)
                self.assertIn(f'id="prep-{number:02}"', guide)
                link = re.search(r"^# (https://leetcode.com/problems/\S+)", text, re.M).group(1)
                self.assertIn(link, guide)
                links.add(link)
        self.assertEqual(len(links), 24)

    def test_in_place_checks_require_updated_list(self):
        from types import SimpleNamespace
        fixture = SimpleNamespace(probe=lambda items: 1, compact=lambda items: 1)
        with self.assertRaises(AssertionError):
            check.algorithms.verify(fixture, "compact", ([None, 2],), (1, [2]))
        with self.assertRaises(AssertionError):
            check.interview.verify(fixture, "probe", (["SKIP", "B"],), (1, ["B", "FREE"]), 3)

    def test_prep_is_part_of_course_sequence(self):
        with patch("sys.argv", ["grader.py", "--core"]), patch.object(
            grader, "grade_level", return_value=["passed"]
        ) as levels, contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(grader.main(), 0)
        self.assertEqual(levels.call_count, 10)
        self.assertEqual(levels.call_args_list[5].args[0], grader.PREP)
        self.assertIn("10_testing", output.getvalue())

    def test_algorithms_then_prep(self):
        with patch("sys.argv", ["grader.py", "--core"]), patch.object(
            grader, "grade_level", side_effect=[["passed"]] * 5 + [["open"] * 24]
        ), contextlib.redirect_stdout(io.StringIO()) as output:
            self.assertEqual(grader.main(), 0)
        self.assertIn("Level 05 - Algorithms", output.getvalue())
        self.assertIn("Next: python grader.py 06 01", output.getvalue())

    def test_local_markdown_links(self):
        pages = list(grader.ROOT.glob("*.md"))
        for group in ("intermediate", "review", "interview_prep", "foundations", "capstones", "assessments"):
            pages.extend((grader.ROOT / group).rglob("README.md"))
        for page in pages:
            relative = page.relative_to(grader.ROOT)
            for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
                if "://" in link or link.startswith("#"):
                    continue
                with self.subTest(page=relative, link=link):
                    self.assertTrue((page.parent / link.split("#")[0]).exists())

    def test_grader_states(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "02_fixture"
            folder.mkdir()
            path = folder / "exercise_01_detect_failed_logins.py"
            cases = [
                ("# untouched", "open"),
                ("(", "failed"),
                ("is_failed_login = bool", "failed"),
            ]
            for source, expected in cases:
                with self.subTest(expected=expected):
                    path.write_text(source, encoding="utf-8")
                    with contextlib.redirect_stdout(io.StringIO()) as output:
                        actual = grader.grade(path, verbose=True)
                    self.assertEqual(actual, expected, output.getvalue())
                    if source.startswith("is_failed_login"):
                        self.assertIn("Score: 3/5", output.getvalue())

    def test_output_and_printed_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "01_fixture"
            folder.mkdir()
            path = folder / "exercise_03_printing.py"
            for value, state in [("Alex", "passed"), ("Kim", "failed")]:
                source = f"first_name = {value!r}\nage = 25\n# TODO 1\nprint(first_name)\n# TODO 2\nprint(age)"
                path.write_text(source, encoding="utf8")
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    result = grader.grade(path, verbose=False)
                self.assertEqual(result, state, output.getvalue())
                self.assertIn(f"Your TODO 1 output: {value}\nYour TODO 2 output: 25", output.getvalue())

    def test_print_before_error_preserves_line_number(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "01_fixture"
            folder.mkdir()
            path = folder / "exercise_01_variables.py"
            path.write_text("print('before')\nunknown_variable", encoding="utf8")
            with contextlib.redirect_stdout(io.StringIO()) as output:
                self.assertEqual(grader.grade(path, False), "failed")
            self.assertIn("Your output: before", output.getvalue())
            self.assertIn("line 2: NameError", output.getvalue())

    def test_current_level_and_focus(self):
        for args, expected in [(["--core"], "02_developers"), (["01"], "01_beginners"),
                               (["01","20"], "01_beginners")]:
            def levels(folder, focus):
                size = grader.LEVEL_SIZES[int(folder.name[:2])-1]
                return ["passed" if folder.name.startswith("01") else "open"] * size
            with patch("sys.argv", ["grader.py", *args]), patch.object(grader, "grade_level", levels):
                with contextlib.redirect_stdout(io.StringIO()) as output:
                    self.assertEqual(grader.main(), 0)
                self.assertIn(expected, output.getvalue())
                self.assertEqual(output.getvalue().count("["), 1)

    def test_success_requires_completion_marker(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "exercise_01_fixture.py"
            path.write_text("pass", encoding="utf-8")
            for message, expected in [("", "failed"), ("Checks complete\n", "passed")]:
                result = subprocess.CompletedProcess([], 0, stdout=message)
                with patch.object(grader.subprocess, "run", return_value=result):
                    with contextlib.redirect_stdout(io.StringIO()):
                        self.assertEqual(grader.grade(path, False), expected)
