"""Exercise the terminal contract without changing saved learner files."""
from contextlib import redirect_stdout
import io
from pathlib import Path
import re
import tempfile
import unittest

import grader


class TerminalTests(unittest.TestCase):
    def test_numbered_prompts_across_tracks(self):
        for folder in grader.FOUNDATIONS + grader.INTERMEDIATE + grader.COURSES:
            for path in folder.glob("exercise_*.py"):
                with self.subTest(path=path.name):
                    text = path.read_text(encoding="utf-8-sig")
                    markers = re.findall(r"^[ \t]*#\s*TODO\s+(\d+)\b", text, re.M)
                    self.assertTrue(markers)
                    self.assertEqual(list(map(int, markers)), list(range(1, len(markers)+1)))

    def feedback(self, folder, number, source):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / folder / f"exercise_{number:02}_fixture.py"
            path.parent.mkdir()
            path.write_text(source, encoding="utf8")
            with redirect_stdout(io.StringIO()) as terminal:
                state = grader.grade(path, verbose=False)
            self.assertEqual(state, "failed", terminal.getvalue())
            return terminal.getvalue()

    def test_duplicate_recheck_keeps_repeated_lines_within_one_call(self):
        result = self.feedback("01_fixture", 16,
            "# TODO 1\ndef welcome():\n    # TODO 2\n    print('sample\\nsample')\n# TODO 3\nwelcome()")
        line = "Your TODO 2 output: sample\n"
        self.assertEqual(result.count(line), 2)
        self.assertIn(line * 2 + "\n[FAIL]", result)

    def test_new_argument_shows_distinct_output(self):
        result = self.feedback("01_fixture", 17,
            "# TODO 1\ndef greet(value):\n    # TODO 2\n    print(value)\n# TODO 3\ngreet('first')")
        for value in ("first", "Jo"):
            self.assertIn(f"Your TODO 2 output: {value}\n\n[FAIL]", result)

    def test_direct_run_and_main_share_one_preview(self):
        result = self.feedback("I01_fixture", 6,
            "# TODO 1\ndef main():\n    print('sample')\n# TODO 2\nif __name__ == '__main__': main()")
        line = "Your TODO 1 output: sample\n"
        self.assertEqual(result.count(line), 1)
        self.assertIn(line + "\n[FAIL]", result)

    def test_foundations_separates_output_from_status(self):
        result = self.feedback("F01_fixture", 2,
            "# TODO 1\nprint('a')\n# TODO 2\nprint('b')")
        self.assertIn("Your TODO 1 output: a\nYour TODO 2 output: b\n\n[FAIL]", result)
