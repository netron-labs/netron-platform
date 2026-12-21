import json
import tempfile
import tkinter as tk
import unittest
from pathlib import Path
from unittest.mock import patch

from desktop import App, budget_balance
from token_cost import Usage, breakdown


class DesktopTests(unittest.TestCase):
    def test_budget(self):
        plans = {key: breakdown(Usage(1000000, 0), rate, 0)
                 for key, rate in (("A", 4), ("B", 2))}
        self.assertEqual(budget_balance(" ", plans), {})
        self.assertEqual(budget_balance("3", plans), {"A": -1, "B": 1})
        self.assertEqual(budget_balance("2", plans)["B"], 0)
        for invalid in ("-1", "NaN", "Infinity", "1e999999", "abc"):
            with self.assertRaises(ValueError):
                budget_balance(invalid, plans)

    def test_comparison_cycle(self):
        try:
            root = tk.Tk()
        except tk.TclError as exc:
            self.skipTest(str(exc))
        self.addCleanup(root.destroy)
        app = App(root)
        root.geometry("800x560")
        root.update()
        _, y, _, height = app.table.bbox(app.table.get_children()[-1])
        self.assertLessEqual(y + height, app.table.winfo_height())
        self.assertEqual(app.report["costs"]["A"]["total"], "4")
        app.compare.set(True)
        for field, value in zip(app.fields[6:], ("1", "3", "0")):
            field.set(value)
        self.assertEqual(app.report["savings_with_B"], "1.5")
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "usage.csv"
            path.write_text("input_tokens,output_tokens,cached_tokens\n1000000,0,500000\n")
            with patch("desktop.filedialog.askopenfilename", return_value=str(path)):
                app.load()
            self.assertEqual(app.records, 1)
            self.assertEqual(app.report["costs"]["B"]["total"], "0.5")
            app.budget.set("0.75")
            self.assertEqual(app.report["remaining"], {"A": "-1.25", "B": "0.25"})
            self.assertEqual(app.records, 1)
            app.copy.invoke()
            self.assertIn("over", root.clipboard_get())
            self.assertIn("Plan B", root.clipboard_get())
            dest = path.with_suffix(".json")
            with patch("desktop.filedialog.asksaveasfilename", return_value=str(dest)):
                app.save.invoke()
            self.assertEqual(json.loads(dest.read_text()), app.report)
            app.fields[0].set("1")
            self.assertIsNone(app.records)
            self.assertIsNone(app.report)
            self.assertTrue(app.save.instate(["disabled"]))
