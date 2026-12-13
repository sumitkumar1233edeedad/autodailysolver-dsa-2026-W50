import unittest
from typing import List

# Import the function from solution_code
from __main__ import sortColors

class TestSortColors(unittest.TestCase):
    def test_example1(self):
        nums = [2,0,2,1,1,0]
        sortColors(nums)
        self.assertEqual(nums, [0,0,1,1,2,2])
    
    def test_example2(self):
        nums = [2,0,1]
        sortColors(nums)
        self.assertEqual(nums, [0,1,2])
    
    def test_example3(self):
        nums = [0]
        sortColors(nums)
        self.assertEqual(nums, [0])
    
    def test_all_zeros(self):
        nums = [0,0,0]
        sortColors(nums)
        self.assertEqual(nums, [0,0,0])
    
    def test_all_ones(self):
        nums = [1,1,1]
        sortColors(nums)
        self.assertEqual(nums, [1,1,1])
    
    def test_all_twos(self):
        nums = [2,2,2]
        sortColors(nums)
        self.assertEqual(nums, [2,2,2])
    
    def test_already_sorted(self):
        nums = [0,0,1,1,2,2]
        sortColors(nums)
        self.assertEqual(nums, [0,0,1,1,2,2])
    
    def test_reverse_sorted(self):
        nums = [2,2,1,1,0,0]
        sortColors(nums)
        self.assertEqual(nums, [0,0,1,1,2,2])
    
    def test_random(self):
        nums = [2,0,1,2,0,1,2,0,1]
        sortColors(nums)
        self.assertEqual(nums, sorted(nums))

if __name__ == "__main__":
    unittest.main()
