import unittest
from typing import List

def move_zeroes(nums: List[int]) -> None:
    '''Modify nums in-place to move all zeros to the end while preserving the order of non-zero elements.'''
    last_non_zero = 0
    for i in range(len(nums)):
        if nums[i] != 0:
            nums[last_non_zero], nums[i] = nums[i], nums[last_non_zero]
            last_non_zero += 1

class TestMoveZeroes(unittest.TestCase):
    def test_example1(self):
        nums = [0, 1, 0, 3, 12]
        move_zeroes(nums)
        self.assertEqual(nums, [1, 3, 12, 0, 0])

    def test_all_zeros(self):
        nums = [0, 0, 0]
        move_zeroes(nums)
        self.assertEqual(nums, [0, 0, 0])

    def test_no_zeros(self):
        nums = [1, 2, 3]
        move_zeroes(nums)
        self.assertEqual(nums, [1, 2, 3])

    def test_single_zero(self):
        nums = [0]
        move_zeroes(nums)
        self.assertEqual(nums, [0])

    def test_single_nonzero(self):
        nums = [5]
        move_zeroes(nums)
        self.assertEqual(nums, [5])

    def test_mixed_negatives(self):
        nums = [0, -1, 0, 3, -2]
        move_zeroes(nums)
        self.assertEqual(nums, [-1, 3, -2, 0, 0])

    def test_already_moved(self):
        nums = [1, 2, 0, 3]
        move_zeroes(nums)
        self.assertEqual(nums, [1, 2, 3, 0])

if __name__ == '__main__':
    unittest.main()
