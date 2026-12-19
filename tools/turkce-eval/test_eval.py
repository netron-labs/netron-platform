import unittest
from eval_tr import normalize, score


class TestEval(unittest.TestCase):
    def test_turkish(self):
        self.assertEqual(normalize("  IŞIK   I\u0307ÇİN "), "ışık için")
        self.assertNotEqual(normalize("I"), normalize("i"))

    def test_statuses(self):
        cases = {k: {"accepted": ["yedi", "7"]} for k in "abc"}
        self.assertEqual(score(cases, {"a": "YEDİ", "b": "6"}),
                         {"a": "doğru", "b": "yanlış", "c": "eksik"})

    def test_invalid(self):
        with self.assertRaises(ValueError):
            score({"a": {"accepted": ["ev"]}}, {"b": "ev"})
        with self.assertRaises(ValueError):
            score({"a": {"accepted": "ev"}}, {})
