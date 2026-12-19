import unittest
from analyze import analyze


class TestAnalyze(unittest.TestCase):
    def test_apostrophe(self):
        data = analyze(["İzmir’de", "I\u0307ZMİR'DE 123"])
        self.assertEqual(data["sik_sozcukler"], {"izmir'de": 2})

    def test_empty(self):
        self.assertEqual(analyze([])["toplam"], 0)

    def test_limit(self):
        data = analyze(["IŞIK ışık göl"], 1)
        self.assertEqual(data, {"toplam": 3, "benzersiz": 2, "tek_gecen": 1,
                                "sik_sozcukler": {"ışık": 2}})
