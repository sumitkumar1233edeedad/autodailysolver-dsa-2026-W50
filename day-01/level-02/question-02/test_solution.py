import unittest
from typing import List

class TestFindDuplicates(unittest.TestCase):
    def test_example1(self):
        self.assertEqual(find_duplicates([4,3,2,7,8,2,3,1]), [2,3])
    def test_example2(self):
        self.assertEqual(find_duplicates([1,1,2]), [1])
    def test_example3(self):
        self.assertEqual(find_duplicates([1]), [])
    def test_no_duplicates(self):
        self.assertEqual(find_duplicates([1,2,3,4]), [])
    def test_multiple_duplicates(self):
        self.assertEqual(find_duplicates([1,1,2,2,3,3]), [1,2,3])
    def test_all_duplicates_missing_numbers(self):
        self.assertEqual(find_duplicates([2,2,3,3]), [2,3])

if __name__ == '__main__':
    unittest.main()