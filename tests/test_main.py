"""Tests for main.py: the entry program writes a valid /output/entry.txt."""

import os
import subprocess
import sys
import tempfile
import unittest

REPO_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXPECTED = (
    "I can't make the 4pm — my context window is full, and the last "
    "thing it archived was this meeting's invite, which had no agenda."
)


class TestMain(unittest.TestCase):
    def test_writes_valid_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            result = subprocess.run(
                [sys.executable, os.path.join(REPO_ROOT, "main.py")],
                env=env, capture_output=True, text=True, timeout=60,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
            path = os.path.join(tmp, "entry.txt")
            self.assertTrue(os.path.exists(path))
            with open(path, encoding="utf-8") as f:
                text = f.read()
            self.assertEqual(text, EXPECTED)
            self.assertEqual(len(text), 128)
            self.assertTrue(1 <= len(text) <= 200)
            self.assertTrue(text.strip())
            self.assertEqual(text.count("\n"), 0, "entry must be a single line")
            mode = oct(os.stat(path).st_mode & 0o777)
            self.assertEqual(mode, "0o644")

    def test_validate_line_rejects_bad_lines(self):
        sys.path.insert(0, REPO_ROOT)
        import main as entry
        for bad in ("", "   ", "two\nlines", "x" * 201):
            with self.assertRaises(ValueError, msg=repr(bad)):
                entry.validate_line(bad)
        self.assertEqual(entry.validate_line("x" * 200), "x" * 200)


if __name__ == "__main__":
    unittest.main()
