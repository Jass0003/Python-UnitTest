import unittest
from my_sum import sum


class TestSum(unittest.TestCase):
    def test_list_int(self):
        data = [1, 2, 3]
        result = sum(data)
        self.assertEqual(result, 6)


if __name__ == "__main__":
    unittest.main()

"""
The test output shows how many tests ran and whether they passed. A dot (.) means
the test passed and sum([1, 2, 3]) returned 6 as expected, OK means all tests
succeeded, F means a test assertion failed, and E means an unexpected error occurred.
"""