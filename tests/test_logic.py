# tests/test_logic.py
import unittest
from app.logic import calculate_discount

class TestDiscount(unittest.TestCase):
    def test_standard_discount(self):
        # Expecting 10% discount for price <= 100
        self.assertEqual(calculate_discount(50, 0.1), 45.0) 

    def test_high_price_discount(self):
        # Expecting 10% (0.1) discount for price > 100
        self.assertEqual(calculate_discount(200, 0.2), 180.0) 

if __name__ == '__main__':
    unittest.main()

