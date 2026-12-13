import unittest
from typing import List

try:
    from solution import linear_search
except ImportError:
    # fallback: assume linear_search is defined in the global namespace
    pass

class TestLinearSearch(unittest.TestCase):
    def test_standard_case(self):
        nums = [4, 2, 7, 1, 3]
        target = 7
        self.assertEqual(linear_search(nums, target), 2)
    def test_target_not_present(self):
        nums = [5, 5, 5]
        target = 6
        self.assertEqual(linear_search(nums, target), -1)
    def test_empty_array(self):
        nums = []
        target = 0
        self.assertEqual(linear_search(nums, target), -1)
    def test_target_at_beginning(self):
        nums = [1, 2, 3]
        target = 1
        self.assertEqual(linear_search(nums, target), 0)
    def test_target_at_end(self):
        nums = [1, 2, 3]
        target = 3
        self.assertEqual(linear_search(nums, target), 2)
    def test_single_element_matching(self):
        nums = [42]
        target = 42
        self.assertEqual(linear_search(nums, target), 0)
    def test_single_element_not_matching(self):
        nums = [42]
        target = 100
        self.assertEqual(linear_search(nums, target), -1)
    def test_negative_numbers(self):
        nums = [-10, -3, 0, 5, -3]
        target = -3
        self.assertEqual(linear_search(nums, target), 1)
    def test_large_array(self):
        nums = list(range(10000))
        target = 9999
        self.assertEqual(linear_search(nums, target), 9999)