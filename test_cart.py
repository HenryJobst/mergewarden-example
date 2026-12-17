import unittest
from cart import total, discounted_total

class CartTest(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(total([60, 60]), 120)

    def test_discount_from_100(self):
        self.assertEqual(discounted_total([60, 60]), 108)
        self.assertEqual(discounted_total([100]), 90)

    def test_no_discount_below_100(self):
        self.assertEqual(discounted_total([99]), 99)
        self.assertEqual(discounted_total([40, 59]), 99)


if __name__ == "__main__":
    unittest.main()
