"""Exercise assessment contracts, progression and isolated submissions."""
from contextlib import redirect_stderr, redirect_stdout
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import grader
import mastery


class MasteryTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.history = self.root / "completion.json"
        self.scores = self.root / "mastery.json"
        history = patch.object(grader, "HISTORY", self.history)
        history.start()
        self.addCleanup(history.stop)

    def cli(self, *args, status=0):
        out = io.StringIO()
        with patch("sys.argv", ["grader.py", *args]), redirect_stdout(out), redirect_stderr(out):
            self.assertEqual(grader.main(), status, out.getvalue())
        return out.getvalue()

    def test_coverage(self):
        levels = grader.FOUNDATIONS + grader.INTERMEDIATE + grader.COURSES
        self.assertEqual(len(levels), 27)
        self.assertEqual(sum(mastery.POINTS), 100)
        self.assertEqual(len(list((grader.ROOT / "assessments").glob("*/*.py"))), 270)
        for folder in levels:
            code = grader.level_id(folder)
            for i, (path, row) in enumerate(mastery.questions(code), 1):
                with self.subTest(code=code, question=i):
                    self.assertTrue(path.name.startswith(f"question_{i:02}_"))
                    self.assertTrue(grader.exercise_path(folder, row["practice"]).is_file())
                    self.assertIn(f"python grader.py {code} --assess", path.read_text(encoding="utf8"))
                    fixed_output = row["mode"] in ("predict", "script") and row["cases"][0][0] == []
                    self.assertGreaterEqual(len(row["cases"]), 1 if fixed_output else 2)
                    self.assertEqual(row["mode"] == "predict", i <= 2)

    def test_score_boundaries(self):
        for score, label in [(65, "NEEDS PRACTICE"), (70, "NEEDS REVIEW"),
                             (80, "PROFICIENT"), (90, "MASTERED")]:
            self.assertEqual(mastery.category(score), label)

    def test_direct_and_automatic_locks_precede_execution(self):
        with patch.object(grader, "grade_level") as grade:
            for args in [("F02",), ("I01", "01"), ("F10", "--assess"), ("06", "01")]:
                self.assertIn("locked", self.cli(*args, status=1))
            with patch.object(grader, "resume_levels", return_value=grader.INTERMEDIATE):
                self.assertIn("F01", self.cli(status=1))
            grade.assert_not_called()

    def test_foundations_to_intermediate(self):
        first = list(grader.tracks().values())[0]
        scores = {code: [85] for code in first[:9]}
        self.assertEqual(mastery.blocker(first, "I01", scores), "F10")
        scores["F10"] = [80, 50]
        self.assertIsNone(mastery.blocker(first, "I01", scores))
        self.assertEqual(mastery.blocker(first, "I02", scores), "I01")

    def test_core_stops_at_assessment(self):
        with patch.object(grader, "grade_level", return_value=["passed"]*20) as grade:
            self.assertIn("01 --assess", self.cli("--core"))
            grade.assert_called_once_with(grader.COURSES[0], None)

    def test_incomplete_or_empty_does_not_record(self):
        with patch.object(grader, "grade_level", return_value=["open"]*10):
            self.assertIn("Complete all", self.cli("F01", "--assess", status=1))
        with patch.object(grader, "grade_level", return_value=["passed"]*10), patch.object(
            mastery, "evaluate", return_value="OPEN"
        ):
            self.assertIn("No attempt recorded", self.cli("F01", "--assess", status=1))
        self.assertFalse(self.scores.exists())
        self.assertFalse(self.history.exists())

    def test_retake_and_saved_pass(self):
        self.history.write_text('{"sequence":2}', encoding="utf8")
        with patch.object(grader, "grade_level", return_value=["passed"]*10):
            for score, misses in [(75, {2, 8}), (80, {2, 3}), (70, {8, 9})]:
                results = ["REVIEW" if i in misses else "PASS" for i in range(10)]
                with patch.object(mastery, "evaluate", side_effect=results):
                    text = self.cli("f1", "--assess", status=int(score < 80))
                    self.assertIn(f"Score: {score}/100", text)
                    self.assertIn("Review these concepts", text)
                    self.assertEqual("Unlocked:" in text, score != 75)
        self.assertEqual(mastery.read_scores(self.scores), {"F01": [75, 80, 70]})
        self.assertIn("best 80%  latest 70%  attempts 3", self.cli("--mastery"))
        self.assertEqual(self.history.read_text(), '{"sequence":2}')
        with patch.object(grader, "grade_level", return_value=["open"]*15):
            self.assertIn("F02", self.cli("F02"))

    def test_corrupt_scores_preserved(self):
        self.scores.write_text('{"F01":[105]}', encoding="utf8")
        self.assertIn("Invalid mastery history", self.cli("--mastery", status=1))
        self.assertEqual(json.loads(self.scores.read_text()), {"F01": [105]})

    def test_cli_conflicts(self):
        for args in [("--assess",), ("F01", "--assess", "--hint", "1"),
                     ("F01", "1", "--assess"), ("C01", "--assess"),
                     ("--mastery", "--all"), ("F01", "--mastery")]:
            with self.subTest(args=args), self.assertRaises(SystemExit) as caught:
                self.cli(*args)
            self.assertEqual(caught.exception.code, 2)

    def test_read_only_dashboard_and_ci(self):
        with patch.object(grader, "grade_level", return_value=["open"]) as grade:
            self.assertIn("NOT ATTEMPTED", self.cli("--mastery"))
            grade.assert_not_called()
            self.cli("--all")
        self.assertFalse(self.scores.exists())
        self.assertFalse(self.history.exists())

    def test_real_question_processes(self):
        for code, i, source, status in [
            ("F01", 0, "# untouched", "OPEN"),
            ("F01", 0, "print(", "SYNTAX line 1"),
            ("F01", 0, "print('wrong')", "REVIEW"),
            ("F01", 0, "raise SystemExit(0)", "REVIEW"),
            ("F01", 0, 'print("North")\nprint("East")', "PASS"),
            ("F01", 3, 'print("wrong")', "REVIEW"),
            ("F08", 2, "def solve(x): return x*x*x", "PASS"),
            ("F08", 2, "def solve(x): print(x*x*x)", "REVIEW"),
            ("I06", 2, "def check(target): pass", "REVIEW"),
            ("I06", 2, "def check(target): assert False", "REVIEW"),
            ("I05", 2, "def solve(xs): return [2*x for x in xs]", "REVIEW"),
            ("07", 2, "def solve(x): return x.isdigit()", "REVIEW"),
        ]:
            with self.subTest(code=code, question=i+1, status=status):
                original, _ = mastery.questions(code)[i]
                path = self.root / code / original.name
                path.parent.mkdir(exist_ok=True)
                path.write_text(source, encoding="utf-8")
                self.assertEqual(mastery.evaluate(path, i), status)
