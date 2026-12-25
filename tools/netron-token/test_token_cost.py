import unittest
from decimal import Decimal
from token_cost import cost, batch_cost, compare_costs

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

    def test_batch(self):
        records = [{"input_tokens": 1000000, "output_tokens": 0},
                   {"input_tokens": 1000000, "output_tokens": 500000, "cached_tokens": 500000}]
        self.assertEqual(batch_cost(records, 2, 4, 1), Decimal("5.5"))
        self.assertEqual(batch_cost([], 2, 4), Decimal(0))

    def test_batch_invalid_count(self):
        with self.assertRaises(ValueError):
            batch_cost([{"input_tokens": 1, "output_tokens": 0, "cached_tokens": 2}], 2, 4)

    def test_compare_costs(self):
        schedules = {"expensive": {"input_rate": 4, "output_rate": 8},
                     "cheap": {"input_rate": 2, "output_rate": 4, "cached_rate": 1}}
        self.assertEqual(compare_costs(1000000, 500000, schedules, 500000),
                         [("cheap", Decimal("3.5")), ("expensive", Decimal("8"))])

    def test_invalid_comparison_schedules(self):
        for schedules in ({}, [], {"model": {}}, {"": {"input_rate": 1, "output_rate": 2}}):
            with self.subTest(schedules=schedules):
                with self.assertRaises(ValueError):
                    compare_costs(100, 20, schedules)
