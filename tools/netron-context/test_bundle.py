import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from context import build, export


class ReviewTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.file = self.root / "a.py"
        self.file.write_text("İğüş😊" * 20, encoding="utf-8")

    def test_exact_unicode_budget(self):
        expected = export(self.root)
        self.assertTrue(expected)
        self.assertEqual(export(self.root, len(expected)), expected)
        self.assertEqual(export(self.root, len(expected)-1), "")

    def test_large_file_does_not_block_smaller_one(self):
        (self.root / "b.md").write_text("small")
        result = build(self.root, 32)
        self.assertEqual(result.skipped["budget"], 1)
        self.assertIn("small", result.markdown)
        self.assertLessEqual(len(result.markdown), 32)

    def test_toggle(self):
        result = build(self.root, omitted={"a.py"})
        self.assertEqual(result.files, [("a.py", 0, "Off")])
        self.assertFalse(result.markdown)
        self.assertIn("a.py", export(self.root))

    def test_report_does_not_copy_content(self):
        (self.root / "config.py").write_text('password = "private"')
        (self.root / "b.py").write_bytes(b"abc\x00")
        (self.root / "c.py").write_bytes(b"\xff")
        result = build(self.root)
        self.assertEqual(result.skipped, {"protected": 2, "unreadable": 1})
        self.assertNotIn("private", str(result.report()))
        self.assertNotIn("config.py", result.markdown)
        self.assertEqual(result.files[0][1], len(result.markdown))

    def test_cli_report_and_no_overwrite(self):
        path = self.root / "result.md"
        cmd = [sys.executable, "context.py", str(self.root), "--report", "--output", str(path)]
        run = subprocess.run(cmd, capture_output=True, check=True)
        self.assertEqual(json.loads(run.stderr)["characters"], len(path.read_text(encoding="utf-8")))
        data = path.read_bytes()
        self.assertNotEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
        self.assertEqual(data, path.read_bytes())

    def test_quoted_credential_field(self):
        self.file.write_text('settings = {"api_key": "example"}')
        self.assertEqual(export(self.root), "")

    def test_nested_fences(self):
        self.file.write_text(chr(96)*5)
        self.assertEqual(export(self.root).splitlines()[1], chr(96)*6)
