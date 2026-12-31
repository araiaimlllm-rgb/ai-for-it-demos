import unittest

from toy_shop import apply_discount


class ApplyDiscountTest(unittest.TestCase):
    def test_discount_twenty_percent_of_fifty_gives_forty(self):
        self.assertEqual(apply_discount(50, 20), 40)

    def test_discount_zero_percent_keeps_price(self):
        self.assertEqual(apply_discount(80, 0), 80)

    def test_discount_hundred_percent_gives_zero(self):
        self.assertEqual(apply_discount(80, 100), 0)


if __name__ == "__main__":
    unittest.main()
