import unittest
from compare import compare


class ComparisonTests(unittest.TestCase):
    cases = {k: {"accepted": ["ışık"]} for k in "abc"}

    def test_constant_total_can_hide_regression(self):
        report = compare(self.cases, {"a": "IŞIK"}, {"b": "ışık"})
        self.assertEqual(report["gerileyen"], ["a"])
        self.assertEqual(report["iyilesen"], ["b"])
        self.assertEqual(report["eksik"], ["a", "c"])
        self.assertEqual(report["once_dogru"], report["sonra_dogru"])

    def test_wrong_to_missing(self):
        report = compare(self.cases, {"a": "x"}, {})
        self.assertEqual(report["degisimler"]["a"], {"once": "yanlış", "sonra": "eksik"})
        self.assertFalse(report["gerileyen"])

    def test_equivalent_answers(self):
        self.assertEqual(compare(self.cases, {"a": "ışık"}, {"a": " IŞIK "})["degisimler"], {})

    def test_unknown_id(self):
        with self.assertRaises(ValueError):
            compare(self.cases, {}, {"d": "ışık"})
