import unittest

from stats import average


class AverageTest(unittest.TestCase):
    def test_average_of_1_2_3_is_2(self):
        self.assertEqual(average([1, 2, 3]), 2)

    def test_average_of_one_number(self):
        self.assertEqual(average([7]), 7)

    def test_average_with_negatives(self):
        self.assertEqual(average([-2, 2]), 0)

    def test_average_of_empty_list_raises_value_error(self):
        with self.assertRaises(ValueError):
            average([])


if __name__ == "__main__":
    unittest.main()
