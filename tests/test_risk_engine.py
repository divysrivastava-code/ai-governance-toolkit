import unittest
from risk_engine import assess

class RiskTests(unittest.TestCase):
    def test_no_controls(self):
        self.assertEqual(assess(5, 5, 0)["residual"], 25)
    def test_reduction(self):
        self.assertEqual(assess(3, 4, 50)["residual"], 6)
    def test_full_estimate(self):
        self.assertEqual(assess(1, 1, 100)["residual"], 0)
    def test_bands(self):
        self.assertEqual(assess(5, 4, 0)["inherent_band"], "Critical")
        self.assertEqual(assess(3, 4, 0)["inherent_band"], "High")
        self.assertEqual(assess(2, 3, 0)["inherent_band"], "Medium")
        self.assertEqual(assess(1, 1, 0)["inherent_band"], "Low")
    def test_invalid(self):
        for args in [(0, 1, 0), (1, 6, 0), (1, 1, 101), (True, 1, 0), (1, 1, -1)]:
            with self.assertRaises(ValueError):
                assess(*args)

if __name__ == "__main__":
    unittest.main()
