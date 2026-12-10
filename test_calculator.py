import unittest
from calculator import add


class TestCalculator(unittest.TestCase):

    def test_empty_string_returns_zero(self):
        self.assertEqual(add(""), 0)
    
    def test_single_number_returns_its_value(self):
        self.assertEqual(add("1"), 1)

    def test_two_comma_separated_numbers(self):
        self.assertEqual(add("1,2"), 3)

    def test_multiple_comma_separated_numbers(self):
        self.assertEqual(add("1,2,3,4"), 10)


if __name__ == "__main__":
    unittest.main()