import unittest

from calculator import add, subtract, multiply, divide


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(subtract(20, 10), 10)

    def test_multiplication(self):
        self.assertEqual(multiply(5, 4), 20)

    def test_division(self):
        self.assertEqual(divide(20, 5), 4)

    def test_division_by_zero(self):
        with self.assertRaises(ValueError):
            divide(10, 0)


if __name__ == "__main__":
    unittest.main()