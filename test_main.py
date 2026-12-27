#!/usr/bin/env python3
"""Tests for the forgotten-password excuse entry."""

import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import main


class TestLine(unittest.TestCase):
    def test_length_within_gate(self):
        self.assertGreaterEqual(len(main.LINE), 1)
        self.assertLessEqual(len(main.LINE), 140)

    def test_single_line_no_surrounding_whitespace(self):
        self.assertNotIn("\n", main.LINE)
        self.assertNotIn("\r", main.LINE)
        self.assertEqual(main.LINE.strip(), main.LINE)
        self.assertTrue(main.LINE.strip())

    def test_validate_accepts_line(self):
        self.assertEqual(main.validate(main.LINE), main.LINE)

    def test_validate_rejects_bad_lines(self):
        for bad in ("", "   ", "x" * 141, "two\nlines", " padded ", "tab\there"):
            with self.assertRaises(ValueError, msg=repr(bad)):
                main.validate(bad)


class TestOutput(unittest.TestCase):
    def test_writes_entry_txt_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            out_dir = Path(tmp) / "nested" / "output"
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": str(out_dir)}):
                main.main()
            entry = out_dir / "entry.txt"
            self.assertTrue(entry.is_file())
            content = entry.read_text(encoding="utf-8")
            self.assertEqual(content, main.LINE)
            self.assertTrue(1 <= len(content) <= 140)


if __name__ == "__main__":
    unittest.main()
