import unittest
from app import add_numbers


class TestAddition(unittest.TestCase):

    def test_add_numbers(self):
        self.assertEqual(add_numbers(10, 20), 30)


if __name__ == "__main__":
    unittest.main()
