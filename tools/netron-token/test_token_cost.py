import unittest
from decimal import Decimal
from token_cost import cost

class CostTests(unittest.TestCase):
    def test_standard(self):
        self.assertEqual(cost(1000000,500000,2,4), Decimal("4"))
    def test_cached(self):
        self.assertEqual(cost(1000000,0,2,4,500000,1), Decimal("1.5"))
    def test_zero(self):
        self.assertEqual(cost(0,0,2,4), 0)
    def test_invalid(self):
        for args in [(-1,0,2,4),(1,0,2,4,2),(1,0,"NaN",4)]:
            with self.assertRaises(ValueError):
                cost(*args)
