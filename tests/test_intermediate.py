"""Check the intermediate curriculum without relying on saved learner work."""
import unittest
from unittest.mock import patch
from types import SimpleNamespace

import grader
import phase_two


class IntermediateTests(unittest.TestCase):
    def test_lessons_and_checks(self):
        self.assertEqual(len(grader.INTERMEDIATE), 7)
        self.assertEqual(sum(grader.INTERMEDIATE_SIZES), 122)
        for i, folder in enumerate(grader.INTERMEDIATE, 1):
            guide = (folder / "README.md").read_text(encoding="utf8")
            size = grader.level_size(f"I{i:02}")
            for number in range(1, size + 1):
                with self.subTest(folder=folder.name, number=number):
                    path = grader.exercise_path(folder, number)
                    self.assertIn(path.name, guide)
                    self.assertGreaterEqual(len(list(phase_two.checks(None, i, number))), 2)

    def test_phase_transition(self):
        path = grader.exercise_path(grader.FOUNDATIONS[-1], 20)
        with patch.object(grader, "latest_attempt", return_value=path):
            self.assertEqual(grader.resume_levels()[:2],
                             [grader.FOUNDATIONS[-1], grader.INTERMEDIATE[0]])

    def test_empty_test_cannot_pass(self):
        module = SimpleNamespace(check=lambda target: None)
        self.assertFalse(any(test() for _, test in phase_two.checks(module, 6, 1)))

    def test_faults_are_independent(self):
        from phase_two.i06 import CASES
        def probe(target):
            for value, expected in CASES[1]:
                self.assertEqual(target(value), expected)
        module = SimpleNamespace(check=probe)
        self.assertTrue(all(test() for _, test in phase_two.checks(module, 6, 1)))
