import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from decimal import Decimal

from token_cost import Usage, breakdown, load_usage, aggregate


class PlanTests(unittest.TestCase):
    def test_charges(self):
        plan = breakdown(Usage(1000000, 500000, 500000), 2, 4, 1)
        self.assertEqual(plan, (1, Decimal("0.5"), 2))
        self.assertEqual(plan.total, Decimal("3.5"))

    def test_free_cache_vs_fallback(self):
        usage = Usage(1000000, 0, 1000000)
        self.assertEqual(breakdown(usage, 2, 1, 0).total, 0)
        self.assertEqual(breakdown(usage, 2, 1).total, 2)

    def test_bad_rows(self):
        for row in [1, {}, {"input_tokens": True, "output_tokens": 0},
                    {"input_tokens": 1, "output_tokens": 0, "cached_tokens": 2}]:
            with self.assertRaisesRegex(ValueError, "Record 2"):
                aggregate([{"input_tokens": 20, "output_tokens": 0}, row])

    def test_csv_bom_and_extra_columns(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.CSV"
            path.write_text("note,input_tokens,output_tokens\nx,1,3\ny,2,4\n", encoding="utf-8-sig")
            self.assertEqual(load_usage(path), (Usage(3, 7), 2))
            for data in ("bad\n", "input_tokens,output_tokens,input_tokens\n",
                         "input_tokens,output_tokens\n2,3.5\n", "input_tokens,output_tokens\n1,2,3"):
                path.write_text(data)
                with self.assertRaises(ValueError):
                    load_usage(path)

    def test_cli_json_comparison(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "data.json"
            path.write_text('[{"input_tokens":1000000,"output_tokens":500000}]')
            cmd = [sys.executable, "token_cost.py", "0", "0", "2", "4", "--batch", str(path)]
            self.assertEqual(subprocess.check_output(cmd).strip(), b"4")
            result = json.loads(subprocess.check_output(cmd + ["--compare", "1", "3", "0"]))
            self.assertEqual(result["B"]["total"], "2.5")
            self.assertEqual(result["savings_with_B"], "1.5")

    def test_cli_invalid_price(self):
        run = subprocess.run([sys.executable, "token_cost.py", "1", "2", "abc", "1"], capture_output=True)
        self.assertEqual(run.returncode, 2)
        self.assertNotIn(b"Traceback", run.stderr)
