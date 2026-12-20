import tempfile
import unittest
from pathlib import Path
from context import export

class ContextTests(unittest.TestCase):
    def test_export_and_exclusions(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "app.py").write_text("print('hello')", encoding="utf-8")
            (root / ".env").write_text("secret", encoding="utf-8")
            (root / "config.py").write_text("api_key = 'example'", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "lib.js").write_text("ignored", encoding="utf-8")
            result = export(root)
            self.assertIn("app.py", result)
            self.assertNotIn("example", result)
            self.assertNotIn("ignored", result)
            self.assertNotIn(".env", result)
            self.assertEqual(export(root, 1), "")
    def test_invalid_budget(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(ValueError):
                export(tmp, 0)

    def test_include_exclude(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for name in ("app.py", "test_app.py", "notes.md"):
                (root / name).write_text("sample", encoding="utf-8")
            result = export(root, include=["*.py"], exclude=["test_*"])
            self.assertIn("## app.py", result)
            self.assertNotIn("test_app.py", result)
            self.assertNotIn("notes.md", result)

if __name__ == "__main__":
    unittest.main()
