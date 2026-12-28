"""C01 grading contracts and isolated terminal behavior."""
import contextlib
import csv
import io
import json
from pathlib import Path
import shutil
import tempfile
import unittest
from unittest.mock import Mock, patch

import capstone_expenses as expenses
import grader


class CapstoneTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.folder = self.root / "capstones" / "C01_personal_expense_tracker"
        shutil.copytree(grader.CAPSTONES[0], self.folder)
        self.history = self.root / "history.json"

    def cli(self, *args, status=0):
        output = io.StringIO()
        with patch.object(grader, "CAPSTONES", [self.folder]), patch.object(
            grader, "HISTORY", self.history
        ), patch("sys.argv", ["grader.py", *args]), contextlib.redirect_stdout(output):
            self.assertEqual(grader.main(), status, output.getvalue())
        return output.getvalue()

    def test_sample_and_guide(self):
        guide = (self.folder / "README.md").read_text(encoding="utf-8")
        with (self.folder / "sample.csv").open(encoding="utf-8", newline="") as stream:
            rows = list(csv.reader(stream))
        self.assertEqual(rows[0], expenses.HEADER)
        self.assertEqual(rows[2][1], "Café, lunch")
        self.assertEqual(sum(int(row[2]) for row in rows[1:]), 1375)
        for index in range(1, 6):
            path = grader.exercise_path(self.folder, index)
            self.assertIn(path.name, guide)
            self.assertIn(f"python grader.py C01 {index:02}", guide)
            self.assertIn("# Grading:", path.read_text(encoding="utf-8"))

    def test_dashboard_and_hint(self):
        for i in range(1, 6):
            grader.exercise_path(self.folder, i).write_text("# untouched", encoding="utf-8")
        output = self.cli("c1")
        self.assertEqual(output.count("[OPEN] Milestone"), 5)
        self.assertIn("Next: python grader.py C01 01", output)
        self.assertIn("C01 - Milestone 01", self.cli("C01", "--hint", "1"))
        path = grader.exercise_path(self.folder, 4)
        path.write_text("def summarize(rows): return {}", encoding="utf-8")
        message = self.cli("C01", "04", status=1)
        self.assertIn("[FAIL] Milestone 4", message)
        self.assertIn("duplicates and case-sensitive categories", message)
        self.assertIn("python grader.py C01 04 --hint 1", message)
        self.assertIn("Milestone 04", self.cli("C01", "--hint", "3"))
        with patch.object(grader, "CAPSTONES", [self.folder]), patch.object(
            grader, "latest_attempt", return_value=path
        ):
            self.assertEqual(grader.resume_levels(), [self.folder])

    def test_progress_is_independent(self):
        self.history.write_text('{"sequence":2,"01":[2]}', encoding="utf-8")
        with patch.object(grader, "grade_level", return_value=["passed"] * 5):
            output = self.cli("C01")
            self.assertIn("completed Capstone C01", output)
            self.assertNotIn("Congratulations", self.cli("C01"))
        saved = json.loads(self.history.read_text(encoding="utf-8"))
        self.assertEqual(saved["01"], [2])
        self.assertEqual(saved["C01"], [1, 2, 3, 4, 5])

    def test_invalid_milestone(self):
        with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as error:
            self.cli("C01", "06")
        self.assertEqual(error.exception.code, 2)

    def test_checker_rejects_common_faults(self):
        module = Mock()
        module.is_valid.return_value = True
        module.load_expenses.return_value = [dict(expenses.BUS, cents="275")]
        module.summarize.return_value = expenses.EMPTY
        module.save_expenses.side_effect = lambda path, rows: path.write_bytes(b"")
        def bad_track(path, rows):
            path.write_bytes(b"")
            raise ValueError("late rejection")
        module.track.side_effect = bad_track
        for number, label in [(1, "reject cents True"), (2, "create CSV with quoted fields"),
                              (3, "ordered purchases and integer cents"),
                              (4, "duplicates and case-sensitive categories"),
                              (5, "preserve prior ledger"), (5, "avoid creating invalid ledger")]:
            with self.subTest(label=label), self.assertRaises(AssertionError):
                dict(expenses.checks(module, number, self.root))[label]()

    def test_integration_accepts_correct_observations(self):
        def replay(path, rows):
            if rows == expenses.PURCHASES:
                records, report = expenses.RECORDS, expenses.REPORT
            elif rows == [expenses.BUS]:
                records, report = expenses.RECORDS[:2], {"total_cents": 275, "by_category": {"Travel": 275}}
            elif not rows:
                records, report = expenses.RECORDS[:1], expenses.EMPTY
            else:
                raise ValueError("invalid fixture")
            with path.open("w", encoding="utf-8", newline="") as stream:
                csv.writer(stream).writerows(records)
            return report

        module = Mock()
        module.track.side_effect = replay
        for label, check in expenses.checks(module, 5, self.root):
            with self.subTest(label=label):
                self.assertTrue(check())
