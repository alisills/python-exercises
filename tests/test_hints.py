"""Check published hints and run the CLI against an isolated course."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

import grader


class HintCoverage(unittest.TestCase):
    def test_all_exercises(self):
        total = 0
        files = set()
        for folder in grader.all_levels():
            code = grader.level_id(folder)
            files.add(grader.HINTS / folder.parent.name / f"{code}.json")
            entries = grader.load_hints(folder)
            self.assertEqual(set(entries), {p.stem for p in folder.glob("exercise_*.py")}, code)
            self.assertEqual(len(entries), grader.level_size(code))
            for key, tiers in entries.items():
                with self.subTest(level=code, exercise=key):
                    self.assertIsInstance(tiers, list)
                    self.assertEqual(len(tiers), 3)
                    self.assertTrue(all(isinstance(t, str) and t.strip() for t in tiers))
                    self.assertEqual(len({t.strip() for t in tiers}), 3)
                    total += len(tiers)
        self.assertEqual(files, set(grader.HINTS.rglob("*.json")))
        self.assertEqual(total, 1332 + 225)


class HintCLI(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        shutil.copy(grader.ROOT / "grader.py", self.root)
        shutil.copy(grader.ROOT / "mastery.py", self.root)
        self.history = self.root / ".practice" / "completion.json"
        self.marker = self.root / "executed"
        self.paths = {}
        for track, code in (("foundations", "F01"), ("intermediate", "I07")):
            folder = self.root / track / f"{code}_fixture"
            folder.mkdir(parents=True)
            (folder / "README.md").touch()
            entries = {}
            for i in range(1, grader.level_size(code) + 1):
                path = folder / f"exercise_{i:02}_sample.py"
                path.write_text("# untouched", encoding="utf-8")
                self.paths[code, i] = path
                entries[path.stem] = [f"{code}-{i}-{t}" for t in range(1, 4)]
            hints = self.root / "hints" / track / f"{code}.json"
            hints.parent.mkdir(parents=True)
            hints.write_text(json.dumps(entries), encoding="utf-8")

    def cli(self, *args, status=0):
        result = subprocess.run(
            [sys.executable, "-B", "-X", "utf8", "grader.py", *args],
            cwd=self.root, capture_output=True, encoding="utf-8", timeout=15,
        )
        self.assertEqual(result.returncode, status, result.stdout + result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result

    def test_explicit_tier_only(self):
        for tier, label in enumerate(("Concept", "Direction", "Breakdown"), 1):
            out = self.cli("f1", "2", "--hint", str(tier)).stdout
            self.assertEqual(out.splitlines(), [
                "F01 - Exercise 02 - Sample", f"[HINT {tier}/3] {label}", "", f"F01-2-{tier}",
            ])
        self.assertFalse(self.history.exists())

    def test_fallback_and_latest_without_side_effects(self):
        self.assertIn("F01-1-1", self.cli("--hint", "1").stdout)
        self.assertIn("I07-1-2", self.cli("I07", "--hint", "2").stdout)
        self.history.parent.mkdir()
        self.history.write_bytes(b'{"sequence":2,"F01":[1]}')
        before = self.history.stat().st_mtime_ns
        older = self.paths["I07", 3]
        older.write_text("open('executed', 'w').close()", encoding="utf-8")
        os.utime(older, (1000000000, 1000000000))
        self.paths["F01", 2].write_text("print(", encoding="utf-8")
        self.assertIn("F01-2-3", self.cli("--hint", "3").stdout)
        self.assertIn("I07-3-2", self.cli("I07", "--hint", "2").stdout)
        self.assertIn("F01-1-1", self.cli("F01", "1", "--hint", "1").stdout)
        self.assertFalse(self.marker.exists())
        self.assertEqual(before, self.history.stat().st_mtime_ns)
        self.assertEqual(self.history.read_bytes(), b'{"sequence":2,"F01":[1]}')

    def test_invalid_arguments(self):
        for args in [("--all",), ("--core",), ("F99",), ("F01", "0"), ("F01", "11")]:
            self.cli(*args, "--hint", "1", status=2)
        for tier in ("0", "4", "two"):
            self.cli("--hint", tier, status=2)

    def test_missing_or_broken_hint_data(self):
        path = self.root / "hints/foundations/F01.json"
        path.unlink()
        for content in (None, "{", "[]", "{}", '{"exercise_01_sample":["a","b"," "]}'):
            if content is not None:
                path.write_text(content, encoding="utf-8")
            self.assertIn("Hint unavailable", self.cli("--hint", "1", status=1).stderr)
        self.assertFalse(self.history.exists())

    def test_failed_grading_suggests_hint(self):
        self.paths["F01", 2].write_text("print(", encoding="utf-8")
        out = self.cli("F01", "02", status=1).stdout
        self.assertIn("python grader.py F01 02 --hint 1", out)
        self.assertIn("Needs work 1", out)
