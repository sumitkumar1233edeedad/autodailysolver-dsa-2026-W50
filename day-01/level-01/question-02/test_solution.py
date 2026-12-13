import unittest
from typing import List

class TestRemoveDuplicates(unittest.TestCase):
    def test_empty(self):
        nums = []
        k = removeDuplicates(nums)
        self.assertEqual(k, 0)
        self.assertEqual(nums, [])
    
    def test_single(self):
        nums = [5]
        k = removeDuplicates(nums)
        self.assertEqual(k, 1)
        self.assertEqual(nums, [5])
    
    def test_all_duplicates(self):
        nums = [2, 2, 2, 2]
        k = removeDuplicates(nums)
        self.assertEqual(k, 1)
        self.assertEqual(nums[:k], [2])
    
    def test_no_duplicates(self):
        nums = [1, 2, 3, 4, 5]
        k = removeDuplicates(nums)
        self.assertEqual(k, 5)
        self.assertEqual(nums, [1, 2, 3, 4, 5])
    
    def test_mixed(self):
        nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
        k = removeDuplicates(nums)
        self.assertEqual(k, 5)
        self.assertEqual(nums[:k], [0, 1, 2, 3, 4])
    
    def test_negative(self):
        nums = [-3, -3, -2, -1, -1, 0, 0, 0, 1]
        k = removeDuplicates(nums)
        self.assertEqual(k, 5)
        self.assertEqual(nums[:k], [-3, -2, -1, 0, 1])

if __name__ == '__main__':
    unittest.main()
