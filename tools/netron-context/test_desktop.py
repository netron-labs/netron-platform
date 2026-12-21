import tempfile
import time
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import patch

from desktop import App


class DesktopTests(unittest.TestCase):
    def test_review_cycle(self):
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        self.addCleanup(root.destroy)
        app = App(root)
        self.addCleanup(app.pool.shutdown)
        root.geometry("800x530")

        def settle():
            deadline = time.monotonic() + 5
            while app.busy and time.monotonic() < deadline:
                root.update()
                time.sleep(.01)
            root.update()
            self.assertFalse(app.busy)

        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "a.py").write_text("hello")
            app.folder.set(folder)
            app.scan.invoke()
            settle()
            self.assertGreater(app.output.winfo_height(), 50)
            self.assertEqual(app.output.get("1.0", "end-1c"), app.bundle.markdown)
            app.copy.invoke()
            self.assertIn("hello", root.clipboard_get())
            app.toggle("0")
            settle()
            self.assertTrue(app.save.instate(["disabled"]))
            app.reset.invoke()
            settle()
            dest = Path(folder) / "out.md"
            with patch("desktop.filedialog.asksaveasfilename", return_value=str(dest)):
                app.save.invoke()
            self.assertEqual(dest.read_text(encoding="utf-8"), app.bundle.markdown)
            app.include.set("*.ts")
            self.assertFalse(app.output.get("1.0", "end-1c"))
            self.assertTrue(app.copy.instate(["disabled"]))
