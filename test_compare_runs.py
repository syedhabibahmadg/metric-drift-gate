from decimal import Decimal
import unittest
from compare_runs import compare


class DriftTests(unittest.TestCase):
    def test_inclusive_boundary(self):
        result = compare({"loss": Decimal(".30")}, {"loss": Decimal(".25")}, Decimal(".05"))
        self.assertEqual(result["outside_tolerance"], [])
        self.assertEqual(result["deltas"], {"loss": "-0.05"})

    def test_missing_and_moved(self):
        result = compare({"a": Decimal(8), "b": Decimal(1)}, {"b": Decimal(2)}, Decimal(0))
        self.assertEqual(result["missing"], ["a"])
        self.assertEqual(result["outside_tolerance"], ["b"])
