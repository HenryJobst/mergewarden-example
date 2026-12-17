import unittest
from cart import total

class CartTest(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(total([60, 60]), 120)


if __name__ == "__main__":
    unittest.main()
