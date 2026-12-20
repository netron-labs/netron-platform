import unittest
from analiz import analyze

class AnalyzeTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(analyze("")["words"], 0)
    def test_turkish_case(self):
        self.assertEqual(analyze("IŞIK ışık İNCİ inci")["unique_words"], 2)
    def test_punctuation(self):
        self.assertEqual(analyze("Merhaba, dünya! 123")["words"], 2)
    def test_unicode(self):
        self.assertEqual(analyze("s\u0327 ş")["unique_words"], 1)

if __name__ == "__main__":
    unittest.main()
