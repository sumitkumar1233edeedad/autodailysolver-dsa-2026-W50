import unittest
from typing import List

def containsDuplicate(nums: List[int]) -> bool:
     '''Return True if any value appears at least twice in nums.'''
     seen = set()
     for num in nums:
         if num in seen:
             return True
         seen.add(num)
     return False

class TestContainsDuplicate(unittest.TestCase):
    def test_example1(self):
        self.assertTrue(containsDuplicate([1, 2, 3, 1]))

    def test_example2(self):
        self.assertFalse(containsDuplicate([1, 2, 3, 4]))

    def test_example3(self):
        self.assertTrue(containsDuplicate([1, 1, 1, 3, 3, 4, 3, 2, 4, 2]))

    def test_no_duplicates_large(self):
        self.assertFalse(containsDuplicate(list(range(10000))))

    def test_all_same(self):
        self.assertTrue(containsDuplicate([5, 5, 5, 5]))

    def test_single_element(self):
        self.assertFalse(containsDuplicate([42]))

    def test_negative_numbers(self):
        self.assertTrue(containsDuplicate([-1, 2, -1, 3]))

if __name__ == '__main__':
    unittest.main()